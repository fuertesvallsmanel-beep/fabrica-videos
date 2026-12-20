"""Renderitza un vídeo de Cuerpo al Límite (horitzontal) o un Short vertical.

Ús:
  python3 motor/render_video.py videos/<id>                              # vídeo llarg → video.mp4
  python3 motor/render_video.py videos/<id> --stills 5,40,120            # fotogrames de prova (horitzontal)
  python3 motor/render_video.py videos/<id> --short 9 13 "Ganxo" short1  # Short vertical de les línies 9–13 → short1.mp4
  python3 motor/render_video.py videos/<id> --short 9 13 "Ganxo" short1 --stills 3,10   # proves del Short
  python3 motor/render_video.py videos/<id> --seg 10 17 tros                       # tros horitzontal de les línies 10–17 → tros.mp4
  Opcions: --range 50 62 (només aquest tros, amb so → clip.mp4) · --workers N (render en paral·lel; per defecte, un per nucli fins a 4)
           --audio (refà només el so sobre el silent.mp4 que ja hi ha)
Necessita: videos/<id>/video.json, timings.json, voz.mp3 (i marca/musica_fondo.mp3 si existeix)
"""
import json, os, re, shutil, subprocess, sys, pathlib, tempfile
from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
import numpy as np, scipy.io.wavfile as wavfile
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
MUSIC = next((p for p in [ROOT.parent / 'marca' / 'musica_fondo_v2.mp3', ROOT.parent / 'marca' / 'musica_fondo.mp3'] if p.exists()), ROOT.parent / 'marca' / 'musica_fondo.mp3')  # la v2 (5/12/2026) si existeix
MUSIC_SH = next((p for p in [ROOT.parent / 'marca' / 'musica_shorts.mp3'] if p.exists()), MUSIC)  # Shorts: enèrgica si existeix (5/12/2026)
FPS = 30
SR = 44100
SCENE_SFX = []   # [(tipus, segon absolut)] que exposen les escenes (fx.js)
SFX_BELOW_VOICE_DB = 10   # els pics dels efectes queden com a mínim 10 dB per sota dels de la veu
SFX_MEAN_BELOW_DB = 17   # i el nivell mitjà, ≈ 17 dB per sota de la veu (abans no se sentien; 5/12/2026)
COUNTERS = {'counter', 'stats', 'gauge', 'bars', 'cells', 'amygdala'}


# ---------------- so ----------------
def synth_pad(total):
    n = int(SR * total); t = np.arange(n) / SR
    chords = [[110, 164.8, 220, 277.2], [98, 146.8, 196, 246.9], [87.3, 130.8, 174.6, 220], [98, 146.8, 196, 293.7]]
    pad = np.zeros(n); seg = 8.0
    for k in range(int(total // seg) + 1):
        ch = chords[k % 4]; s0 = int(k * seg * SR); s1 = min(n, int((k + 1) * seg * SR + SR))
        if s0 >= n: break
        tt = t[s0:s1] - k * seg; env = np.clip(tt / 2, 0, 1) * np.clip((seg + 1 - tt) / 2, 0, 1)
        for f in ch: pad[s0:s1] += np.sin(2 * np.pi * f * tt) * env * .035
    return pad * np.clip(t / 3, 0, 1) * np.clip((total - t) / 3, 0, 1)


def sfx_track(total, SH, t_off=0.0):
    """Efectes per pla (SH ve del motor: tipus, t0, t1, transició i esdeveniments de l'escena):
    cortineta = whoosh, tall = cop curt, rellotges, comptadors, batecs, segells i ambients propis de cada lloc
    (motor del cotxe, grills, teclat, escàner, cor…)."""
    from scipy.signal import butter, lfilter
    n = int(SR * total); out = np.zeros(n); rng = np.random.default_rng(2)
    def put(at, sig, g=1.0):
        i0 = int(round((at - t_off) * SR)); s0 = 0
        if i0 < 0: s0, i0 = -i0, 0
        if i0 >= n or s0 >= len(sig): return
        e = min(len(sig) - s0, n - i0); out[i0:i0 + e] += sig[s0:s0 + e] * g
    def tone(f0, f1, dur, decay):
        tt = np.arange(int(dur * SR)) / SR; f = np.linspace(f0, f1, len(tt))
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * decay)
    def filt(x, lo=None, hi=None, order=2):
        if lo and hi: b, a = butter(order, [lo / (SR / 2), hi / (SR / 2)], 'band')
        elif lo: b, a = butter(order, lo / (SR / 2), 'high')
        else: b, a = butter(order, hi / (SR / 2), 'low')
        return lfilter(b, a, x)
    def fade(x, fi=.3, fo=.3):
        m = len(x); e = np.ones(m); a, b = min(int(fi * SR), m), min(int(fo * SR), m)
        if a: e[:a] *= np.linspace(0, 1, a)
        if b: e[-b:] *= np.linspace(1, 0, b)
        return x * e
    def noise(d): return rng.standard_normal(max(1, int(d * SR)))
    m = int(.55 * SR)
    whoosh = filt(noise(.55), 300, 5000) * np.sin(np.linspace(0, np.pi, m)) ** 2 * .3
    cutk = filt(noise(.16), 1500, 9000) * np.exp(-np.arange(int(.16 * SR)) / SR * 30) * .12; cutk[:int(.14 * SR)] += tone(140, 70, .14, 22) * .16
    tick = tone(2400, 2200, .04, 90) * .25
    blip = lambda k: tone(500 + 90 * k, 700 + 90 * k, .07, 40) * .12
    beat = tone(70, 45, .18, 18) * .5
    thump = tone(110, 60, .25, 14) * .18
    stamp = tone(90, 40, .35, 11) * .55
    stamp_hi = filt(noise(.12), 800, None) * np.exp(-np.arange(int(.12 * SR)) / SR * 40) * .25
    def car(d):
        t = np.arange(int(d * SR)) / SR; f0 = 36 + 2.5 * np.sin(2 * np.pi * .13 * t); ph = 2 * np.pi * np.cumsum(f0) / SR
        eng = sum(np.sin(h * ph) / h for h in range(1, 8)) * (1 + .25 * np.sin(ph * .5))
        eng = filt(eng, None, 400) * .05; road = filt(noise(d), 40, 380) * .065
        sw = np.zeros(len(t))
        for x in np.arange(.6, d, 1.2):
            i0 = int(x * SR); s = filt(noise(.5), 400, 3000) * np.sin(np.linspace(0, np.pi, int(.5 * SR))) ** 3 * .035
            e = min(len(s), len(sw) - i0); sw[i0:i0 + e] += s[:e] if e > 0 else 0
        return fade(eng + road + sw, .25, .25)
    def rumble():
        d = .75; t = np.arange(int(d * SR)) / SR; pul = (np.sin(2 * np.pi * 26 * t) > 0) * 1.0
        x = filt(noise(d), 30, 260) * pul * .45 + np.sin(2 * np.pi * 62 * t) * pul * .18
        return x * np.minimum(1, t / .04) * np.minimum(1, (d - t) / .15)
    def night(d):
        t = np.arange(int(d * SR)) / SR; x = filt(noise(d), None, 300) * .008
        for f, per, off in ((4300, .95, .1), (4720, 1.3, .55)):
            u = (t + off) % per; gate = ((u < .27) & ((u * 30) % 1 < .55)) * 1.0
            x += np.sin(2 * np.pi * f * t) * filt(gate, None, 300) * .02
        return fade(x, .3, .3)
    def birds(d):
        t = np.arange(int(d * SR)) / SR; x = filt(noise(d), None, 400) * .006
        for c in np.arange(.4, d - .4, .9):
            if rng.random() < .65:
                dd = .14; tt = np.arange(int(dd * SR)) / SR; f = 2600 + 900 * np.sin(np.pi * tt / dd) + rng.random() * 600
                s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dd) ** 2 * .03; i0 = int(c * SR); e = min(len(s), len(x) - i0); x[i0:i0 + e] += s[:e]
        return fade(x, .3, .3)
    def buzz():
        d = .32; t = np.arange(int(d * SR)) / SR; s = np.sign(np.sin(2 * np.pi * 165 * t)) * .5 + np.sin(2 * np.pi * 330 * t) * .3
        s = filt(s, None, 900) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .03) * .16
        return np.concatenate([s, np.zeros(int(.14 * SR)), s])
    def alarm(d):
        t = np.arange(int(d * SR)) / SR; on = ((t % .5) < .32) & (((t % .5) * 8) % 1 < .6)
        return np.sin(2 * np.pi * 2350 * t) * filt(on * 1.0, None, 400) * .085
    def typing(d):
        x = np.zeros(int(d * SR)); c = 0.0
        while c < d - .05:
            k = filt(noise(.012), 1800, 7000) * np.exp(-np.arange(int(.012 * SR)) / SR * 400) * (.05 + .05 * rng.random())
            i0 = int(c * SR); e = min(len(k), len(x) - i0); x[i0:i0 + e] += k[:e]
            c += rng.exponential(.085) + .03 + (.45 if rng.random() < .06 else 0)
        return x
    def scan(d):
        t = np.arange(int(d * SR)) / SR; f = np.linspace(240, 900, len(t)); ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + .35 * np.sin(2 * ph)) * (.6 + .4 * np.sin(2 * np.pi * 14 * t)) * .05 + filt(noise(d), 2500, None) * .012
        return fade(s, .08, .12)
    beep = np.concatenate([tone(1320, 1320, .09, 4) * .11, np.zeros(int(.04 * SR)), tone(1760, 1760, .14, 6) * .11])
    def zoom(d):
        t = np.arange(int(d * SR)) / SR; s = filt(noise(d), 300, 4000) * (t / d) ** 2 * .22 + np.sin(2 * np.pi * np.cumsum(np.linspace(180, 900, len(t))) / SR) * (t / d) ** 2 * .05
        return np.concatenate([s, thump * 1.6])
    lub, dub = tone(62, 44, .14, 22) * .55, tone(78, 56, .11, 28) * .38
    def breath(d, o, a):
        t = np.arange(int(d * SR)) / SR; lt = t + (a - o); env = np.abs(np.cos(1.7 * lt)) ** 2
        return fade(filt(noise(d), 400, 1800) * env * .035, .2, .3)
    # sons de les escenes GSAP de fx.js (cada escena diu quan passa cada cosa: o.sfx)
    click = np.pad(tone(1800, 900, .05, 70) * .22, (0, int(.03 * SR))) + tone(300, 180, .08, 40) * .25
    m2 = int(.4 * SR); w2 = np.convolve(rng.standard_normal(m2), np.ones(25) / 25, 'same') * np.sin(np.linspace(0, np.pi, m2)) ** 2 * .22
    KIND = {'whoosh': w2, 'click': click, 'stamp': stamp * .9, 'pop': tone(600, 1100, .06, 50) * .14, 'tick': tick * .8, 'thump': thump, 'blip': blip(3)}
    # sons nous (5/12/2026): termòmetre que baixa/puja (escombrada amb «clics» de rosca), gel que cruix, brillantor de congelació, cop d'aigua
    def sweep(f0, f1, d=.9):
        tt = np.arange(int(d * SR)) / SR; f = np.geomspace(f0, f1, len(tt)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * .16
        rk = np.zeros(len(tt)); [rk.__setitem__(slice(int(q * d / 9 * SR), int(q * d / 9 * SR) + 300), tone(2400, 1800, 300 / SR, 200)[:300] * .12) for q in range(9) if int(q * d / 9 * SR) + 300 <= len(tt)]
        return fade(s + rk, .03, .25)
    crack = np.zeros(int(.3 * SR))
    for q in range(5): c = filt(noise(.05), 1500, 9000) * np.exp(-np.arange(int(.05 * SR)) / SR * 90) * (.5 - .08 * q); i0 = int(q * .045 * SR); crack[i0:i0 + len(c)] += c
    shimmer = fade(sum(np.sin(2 * np.pi * f * np.arange(int(1.2 * SR)) / SR) * np.exp(-np.arange(int(1.2 * SR)) / SR * 3) for f in (2093, 2637, 3136, 4186)) * .05, .01, .4)
    KIND.update({'fall': sweep(1400, 380), 'rise': sweep(380, 1400), 'crack': crack, 'shimmer': shimmer, 'splash': fade(filt(noise(.7), 300, 5000) * .3 * np.exp(-np.arange(int(.7 * SR)) / SR * 6), .005, .2)})
    # sintonia de marca (3 notes de marimba, igual a tots els vídeos): a la fitxa experimento i al tancament
    def mar(f, dur=.45): tt = np.arange(int(dur * SR)) / SR; return (np.sin(2 * np.pi * f * tt) + .35 * np.sin(2 * np.pi * 4 * f * tt) * np.exp(-tt * 30)) * np.exp(-tt * 9)
    logo = np.zeros(int(1.1 * SR))
    for k, (f, g) in enumerate(((523.25, .5), (659.25, .5), (987.77, .65))): i0 = int(k * .13 * SR); x = mar(f) * g * .55; logo[i0:i0 + len(x)] += x[:len(logo) - i0]
    # ambients i sons dels llocs nous (28/11/2026): nau, buit, espai, bar
    def hum(d):
        t = np.arange(int(d * SR)) / SR; x = (np.sin(2 * np.pi * 55 * t) + .5 * np.sin(2 * np.pi * 110 * t)) * .012 + filt(noise(d), None, 200) * .02
        return fade(x, .4, .4)
    def hiss(d):
        t = np.arange(int(d * SR)) / SR; env = np.exp(-t / (d * .45)) * np.minimum(1, t / .03)
        return filt(noise(d), 1200, 9000) * env * .22 + filt(noise(d), 80, 600) * env * .25
    def refill(d):
        t = np.arange(int(d * SR)) / SR; env = np.minimum(1, t / (d * .7)) * np.minimum(1, (d - t) / .3)
        return filt(noise(d), 600, 5000) * env * .08
    def klaxon(d):
        t = np.arange(int(d * SR)) / SR; f = np.where((t % .9) < .45, 620, 520); s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5
        return filt(s, None, 1800) * (((t % .9) % .45) < .38) * .05 * np.minimum(1, (d - t) / .2)
    def spacebed(d):
        t = np.arange(int(d * SR)) / SR; x = filt(noise(d), None, 120) * .03 + np.sin(2 * np.pi * 41 * t) * .006 * (1 + .3 * np.sin(2 * np.pi * .1 * t))
        return fade(x, .6, .6)
    def servo(d):
        t = np.arange(int(d * SR)) / SR; f = 180 + 40 * np.sin(2 * np.pi * .7 * t); s = np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR)
        return fade(filt(s, None, 1500) * .035, .2, .2)
    def barbed(d):
        x = filt(noise(d), 200, 900) * .012
        for c in np.arange(.5, d - .3, 1.3):
            if rng.random() < .55:
                s = tone(3200 + rng.random() * 900, 3000, .25, 18) * .02; i0 = int(c * SR); e = min(len(s), len(x) - i0); x[i0:i0 + e] += s[:e]
        return fade(x, .4, .4)
    clink = tone(3400, 3300, .5, 9) * .1; clink[:int(.35 * SR)] += tone(5100, 5000, .35, 12) * .05
    press = np.concatenate([tone(160, 90, .12, 25) * .35, np.zeros(int(.05 * SR)), tone(880, 880, .25, 8) * .08])
    def disco(d):
        t = np.arange(int(d * SR)) / SR; kick = np.zeros(len(t))
        for c in np.arange(0, d, .5):
            s = tone(110, 50, .18, 20) * .12; i0 = int(c * SR); e = min(len(s), len(kick) - i0); kick[i0:i0 + e] += s[:e]
        bass = np.sin(2 * np.pi * np.where((t % 2) < 1, 98, 110) * t) * .02 * ((t % .25) < .18)
        return fade(kick + bass, .2, .3)
    KIND.update({'clink': clink, 'press': press, 'pop2': tone(900, 1500, .05, 60) * .08})
    # 004 hipotèrmia (5/12/2026): vent de muntanya, dents que castanyetegen, aigua del tanc, cop d'aigua
    def wind(d):
        x = filt(noise(d), 200, 1400); t = np.arange(len(x)) / SR; return fade(x * (.035 + .025 * np.sin(2 * np.pi * .23 * t) + .015 * np.sin(2 * np.pi * .61 * t)), .8, .8)
    def chatter(d):
        o = np.zeros(int(d * SR)); k = 0.0
        while k < d - .05: c = filt(noise(.012), 1800, 6000) * .05 * np.exp(-np.arange(int(.012 * SR)) / SR * 300); i0 = int(k * SR); o[i0:i0 + len(c)] += c[:len(o) - i0]; k += .055 + .02 * rng.random()
        return fade(o, .1, .2)
    def water(d):
        x = filt(noise(d), 120, 900) * .02; t = np.arange(len(x)) / SR; x *= (1 + .5 * np.sin(2 * np.pi * .7 * t))
        for b in np.arange(.2, d - .2, .37): bb = tone(500 + 400 * rng.random(), 900 + 600 * rng.random(), .07, 40) * .03; i0 = int(b * SR); x[i0:i0 + len(bb)] += bb[:len(x) - i0]
        return fade(x, .5, .5)
    splash = fade(filt(noise(.7), 300, 5000) * .12 * np.exp(-np.arange(int(.7 * SR)) / SR * 6), .005, .2)
    for s in SH:
        if s['type'] == 'experimento': put(s.get('ta', s['t0']) + .35, logo)
        if s['type'] == 'endcard': put(s.get('ta', s['t0']) + .25, logo)
    # 20/12/2026 (Shorts S01): error de teclat, batec suau, claus que dringuen, bip de rellotge; ambients amb durada («wind:4.4»)
    errs = np.concatenate([tone(220, 200, .09, 18) * .16, np.zeros(int(.03 * SR)), tone(180, 160, .12, 16) * .16])
    def jingle():
        o = np.zeros(int(.45 * SR))
        for q in range(5):
            f = 3800 + 900 * rng.random(); c = tone(f, f * .98, .16, 30) * .05; c[:int(.1 * SR)] += tone(f * 1.5, f * 1.48, .1, 40)[:int(.1 * SR)] * .025; i0 = int(q * .055 * SR); o[i0:i0 + len(c)] += c[:len(o) - i0]
        return o
    KIND.update({'err': errs, 'lub': np.concatenate([lub * .7, np.zeros(int(.12 * SR)), dub * .7]), 'jingle': jingle(), 'beep': beep})
    # 20/12/2026 (especial de Nadal): cascavells del trineu, foc que espurneja, xiulet de velocitat, bang sònic, frenada, molla
    def bells(d):
        o = np.zeros(int(d * SR)); c = 0.0
        while c < d - .1:
            for q in range(3):
                f = 5200 + 1500 * rng.random(); s = tone(f, f * .97, .09, 45) * .03; s[:int(.06 * SR)] += filt(noise(.06), 4000, 12000) * .02 * np.exp(-np.arange(int(.06 * SR)) / SR * 60)
                i0 = int((c + q * .045) * SR); e = min(len(s), len(o) - i0); o[i0:i0 + e] += s[:e] if e > 0 else 0
            c += .21 + .03 * rng.random()
        t_ = np.arange(len(o)) / SR; return fade(o * (.75 + .25 * np.sin(2 * np.pi * 2.4 * t_)), .1, .3)
    def fire(d):
        x = filt(noise(d), 200, 1800) * .03
        for c in np.arange(.05, d - .05, .07):
            if rng.random() < .5: k = filt(noise(.02), 1500, 8000) * np.exp(-np.arange(int(.02 * SR)) / SR * 200) * (.06 + .06 * rng.random()); i0 = int(c * SR); x[i0:i0 + len(k)] += k[:len(x) - i0]
        return fade(x, .3, .3)
    tt_ = np.arange(int(1.1 * SR)) / SR
    whistle = fade(np.sin(2 * np.pi * np.cumsum(np.geomspace(500, 2600, len(tt_))) / SR) * .05 * (tt_ / 1.1) + filt(noise(1.1), 800, 6000) * .05 * (tt_ / 1.1) ** 2, .05, .1)
    boom = tone(70, 30, .7, 5) * .55 + filt(noise(.7), 40, 400) * .3 * np.exp(-np.arange(int(.7 * SR)) / SR * 6)
    tt2 = np.arange(int(.8 * SR)) / SR; screech = fade((np.sin(2 * np.pi * (2400 + 300 * np.sin(2 * np.pi * 9 * tt2)) * tt2) * .04 + filt(noise(.8), 2000, 7000) * .05) * np.exp(-tt2 * 1.5), .02, .2)
    tt3 = np.arange(int(.6 * SR)) / SR; boing = np.sin(2 * np.pi * np.cumsum(180 + 260 * np.sin(2 * np.pi * 7 * tt3) * np.exp(-tt3 * 4)) / SR) * .16 * np.exp(-tt3 * 5)
    KIND.update({'whistle': whistle, 'boom': boom, 'screech': screech, 'boing': boing})
    BEDS = {'wind': wind, 'space': spacebed, 'night': night, 'hum': hum, 'bells': bells, 'fire': fire}
    for kind, at in SCENE_SFX:
        if ':' in kind:
            nm, dd = kind.split(':', 1)
            if nm in BEDS: put(at, BEDS[nm](float(dd) + .3))
            continue
        if kind in KIND: put(at, KIND[kind])
        if kind == 'stamp': put(at, stamp_hi, .8)
    for i, s in enumerate(SH):
        t0, b, typ = s['t0'], s['t1'], s['type']; a = s.get('ta', t0)  # a = rellotge intern de l'escena (amb pre-roll)
        # transicions sense so (el Manel no el vol)
        if typ == 'clock':
            for k in range(8): put(a + .1 + k * .18, tick)
        if typ in COUNTERS:
            for k in range(10): put(a + .35 + k * .14, blip(k))
        if typ == 'amygdala':
            x = a + 1.3
            while x < b - .3: put(x, beat); put(x + .22, beat, .6); x += .95
        if typ == 'experimento': put(a + .75, stamp); put(a + .78, stamp_hi)
        if typ == 'veredicto': put(a + 1.3, stamp); put(a + 1.33, stamp_hi)
        if b - a > 6.5: put(a + (b - a) * .52, thump)
        for e in s.get('ev') or []:
            k, t, d = e['k'], e['t'], max(.1, e.get('d', .5))
            if k == 'car': put(t, car(d + .3))
            elif k == 'rumble': put(t, rumble())
            elif k == 'night': put(t, night(d + .3))
            elif k == 'birds': put(t, birds(d + .3))
            elif k == 'buzz': put(t, buzz())
            elif k == 'alarm': put(t, alarm(d))
            elif k == 'typing': put(t, typing(d))
            elif k == 'scan': put(t, scan(d))
            elif k == 'beep': put(t, beep)
            elif k == 'zoom': put(t, zoom(d))
            elif k == 'heart':
                bpm = e.get('bpm', 1.25); o = a; j = int(np.ceil((t - o) * bpm - .25))
                while o + (j + .25) / bpm < t + d - .2: x = o + (j + .25) / bpm - .03; put(x, lub); put(x + .2, dub); j += 1
            elif k == 'breath': put(t, breath(d, a, t))
            elif k == 'hum': put(t, hum(d + .3))
            elif k == 'hiss': put(t, hiss(d))
            elif k == 'refill': put(t, refill(d))
            elif k == 'klaxon': put(t, klaxon(d))
            elif k == 'space': put(t, spacebed(d + .3))
            elif k == 'pop': put(t, KIND['pop2'])
            elif k == 'servo': put(t, servo(d))
            elif k == 'bar': put(t, barbed(d + .3))
            elif k == 'clink': put(t, clink)
            elif k == 'press': put(t, press)
            elif k == 'disco': put(t, disco(d))
            elif k == 'wind': put(t, wind(d + .3))
            elif k == 'chatter': put(t, chatter(d))
            elif k == 'water': put(t, water(d + .3))
            elif k == 'splash': put(t, splash)
            elif k in KIND: put(t, KIND[k])  # qualsevol so del diccionari (fall, rise, crack, shimmer…)
            elif k == 'fill':
                nn = e.get('n', 12)
                for q in range(nn): put(t + q * d / nn, blip(q % 10), .8)
    return out


def load_audio(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768


REF_RMS_DB = None


def loop_ready(path):
    """Pista preparada per anar en bucle (5/12/2026): treu el fos final (les pistes de vidIQ acaben esvaint-se),
    uneix el final amb el principi amb un fos encreuat d'1 s (sense forat ni salt) i iguala el volum mitjà
    al de la pista antiga (marca/musica_fondo.mp3), que és la que dona el balanç veu/música ja validat."""
    global REF_RMS_DB
    m = load_audio(path); F = SR // 2
    fr = np.sqrt(np.mean(m[:len(m) // F * F].reshape(-1, F) ** 2, axis=1)) + 1e-9; med = np.median(fr)
    k = len(fr)
    while k > 4 and fr[k - 1] < med * .5: k -= 1  # mig segons a mig segons, mentre el final sigui > 6 dB més fluix
    m = m[:k * F]; xf = SR
    if len(m) > 4 * xf: r = np.linspace(0, 1, xf); m = np.concatenate([m[:xf] * r + m[-xf:] * (1 - r), m[xf:-xf]])
    if REF_RMS_DB is None:
        ref = ROOT.parent / 'marca' / 'musica_fondo.mp3'; REF_RMS_DB = 20 * np.log10(np.sqrt(np.mean(load_audio(ref) ** 2)) + 1e-9) if ref.exists() else -20.0
    g = 10 ** ((REF_RMS_DB - 20 * np.log10(np.sqrt(np.mean(m ** 2)) + 1e-9)) / 20)
    return m * g


ACTS = {'calma': (.70, 1800, None, 0.00), 'tension': (.90, None, None, .33), 'climax': (1.0, None, None, .62), 'alivio': (.75, 3500, 150, .15)}  # guany, pas-baix, pas-alt, tros de la pista


def music_track(total, t_off=0.0, acts=None, short=False):
    """Pista de música. acts = [(segon_absolut, nivell)]: cada acte agafa un tros diferent de la pista i un so propi
    (calma suau i sense aguts, tensió present, clímax plena amb un cop, alleujament obert), amb fosos de 1,5 s (3/12/2026).
    Als Shorts: la pista enèrgica, sense fos final (tall sec)."""
    src = MUSIC_OVR[0] or (MUSIC_SH if short else MUSIC)  # pista pròpia del vídeo si video.json té "musica" (20/12/2026)
    if not (src.exists() and src.stat().st_size > 10000): return synth_pad(total)
    m = loop_ready(src); n = int(SR * total); t = np.arange(n) / SR
    def loop(off_s, start_abs):  # la pista com si arrenqués al segon off_s de la pista en el moment absolut start_abs
        return m[(int(off_s * SR) + np.arange(n) + int(round((t_off - start_abs) * SR))) % len(m)]
    if acts and not short:
        from scipy.signal import butter, sosfilt
        acts = sorted(acts); res = np.zeros(n)
        for j, (ta, lv) in enumerate(acts):
            g, lp, hp, off = ACTS.get(lv, ACTS['tension']); tb = acts[j + 1][0] if j + 1 < len(acts) else 1e9
            x = loop(off * len(m) / SR, ta)
            if lp: x = sosfilt(butter(2, lp, 'low', fs=SR, output='sos'), x)
            if hp: x = sosfilt(butter(2, hp, 'high', fs=SR, output='sos'), x)
            w = np.clip((t + t_off - ta) / 1.5 + .5, 0, 1) * np.clip((tb - (t + t_off)) / 1.5 + .5, 0, 1)  # fosos de 1,5 s centrats al canvi
            res += x * g * w
            if lv == 'climax' and t_off - .1 <= ta < t_off + total:  # cop greu al canvi a clímax
                k = int((ta - t_off) * SR); tt = np.arange(int(.9 * SR)) / SR; hit = np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 9)) * tt) * np.exp(-tt * 4.5) * .9
                e = min(len(hit), n - k); res[k:k + e] += hit[:e]
        reps = res
    else:
        reps = loop(0, 0) if not short else loop(0, t_off)
    fo = .05 if short else 2
    return reps * np.clip(t / (.05 if short else 1.5), 0, 1) * np.clip((total - t) / fo, 0, 1)


def limit_sfx(bed, vdir, t_off, total):
    """Que els efectes no tapin mai la veu: pics ≥ SFX_BELOW_VOICE_DB per sota dels de la veu i,
    on sonen, ≥ 16 dB de mitjana per sota de la veu parlada. Escriu l'informe a so.json."""
    v = load_audio(VOICE[0])[int(t_off * SR):int((t_off + total) * SR)]
    db = lambda x: 20 * np.log10(max(float(x), 1e-9))
    fr = lambda x: np.sqrt(np.mean(x[:len(x) // 1024 * 1024].reshape(-1, 1024) ** 2, axis=1)) if len(x) >= 1024 else np.array([0.0])
    vpk = np.percentile(np.abs(v), 99.9) if len(v) else .5; vf = fr(v); vrms = np.sqrt(np.mean(vf[vf > .02] ** 2)) if (vf > .02).any() else .1
    bf = fr(bed); act = bf[bf > 1e-3]; brms = np.sqrt(np.mean(act ** 2)) if len(act) else 0
    bpk = np.max(np.abs(bed)) if len(bed) else 0
    # Abans: un sol guany global (el pic més fort ho aixafava tot: el 004 va quedar 28 dB per sota de la veu i no se sentia res).
    # Ara: nivell mitjà ≈ 17 dB sota la veu (se sent, però darrere) i un limitador ràpid que retalla només els pics que passen de −10 dB.
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    g = 10 ** (-SFX_MEAN_BELOW_DB / 20) * vrms / brms if brms > 0 else 1.0
    bed = bed * g; thr = 10 ** (-SFX_BELOW_VOICE_DB / 20) * vpk
    env = maximum_filter1d(np.abs(bed), int(.012 * SR)); gl = np.minimum(1.0, thr / np.maximum(env, 1e-9))
    gl = uniform_filter1d(np.minimum.accumulate(gl[::-1])[::-1] if False else gl, int(.006 * SR)); bed = bed * np.minimum(gl, 1.0)
    bpk = np.max(np.abs(bed)) if len(bed) else 0; bf = fr(bed); act = bf[bf > 1e-3]; brms = np.sqrt(np.mean(act ** 2)) if len(act) else 0; g = 1.0
    rep = {'veu_pic_dB': float(round(db(vpk), 1)), 'efectes_pic_dB': float(round(db(bpk * g), 1)), 'marge_pic_dB': float(round(db(vpk) - db(bpk * g), 1)),
           'marge_mitjana_dB': float(round(db(vrms) - db(brms * g), 1)) if brms else None, 'guany_aplicat': float(round(g, 3))}
    (vdir / 'so.json').write_text(json.dumps(rep, indent=1)); print('  so:', rep, flush=True)
    return bed * g


def mix(vdir, SH, total, t_off, video_in, out, acts=None, short=False):
    bed = sfx_track(total, SH, t_off)
    bed = limit_sfx(bed, vdir, t_off, total)
    wavfile.write(str(vdir / 'sfx.wav'), SR, (np.stack([bed, bed], 1) * 32767).clip(-32767, 32767).astype(np.int16))
    mus = music_track(total, t_off, acts, short)
    wavfile.write(str(vdir / 'music.wav'), SR, (np.stack([mus, mus], 1) * 32767 * .9).clip(-32767, 32767).astype(np.int16))
    # la música baixa sola quan parla la veu (sidechain)
    fc = ('[1:a]aresample=44100,asplit=2[v1][v2];'
          '[3:a]volume=' + ('0.38' if short else '0.24') + '[mu];[mu][v1]sidechaincompress=threshold=0.015:ratio=10:attack=15:release=500[duck];'
          '[2:a]volume=1.0[fx];[v2][duck][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(video_in), '-ss', f'{t_off:.3f}', '-t', f'{total:.3f}', '-i', str(VOICE[0]),
                    '-i', str(vdir / 'sfx.wav'), '-i', str(vdir / 'music.wav'), '-filter_complex', fc,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', str(out)], check=True)


# ---------------- imatge ----------------
PAUSA = 0.5   # segons de silenci afegits entre línies de la veu (respira; el Manel ho volia menys atapeït)
VOICE = [None]
MUSIC_OVR = [None]


def paced(vdir, V, T):
    """Afegeix PAUSA s de silenci abans de cada línia (excepte la primera) i retorna els temps nous.
    La veu original no es toca: es desa voz_p.wav. video.json pot canviar-ho amb "pausa": 0.3."""
    gap = float(V.get('pausa', PAUSA)); src = vdir / 'voz.mp3'
    nL = len(V['lines']); st = T['starts'][:nL]; end = T['starts'][nL] if len(T['starts']) > nL else None  # les línies dels Shorts (al final de la veu) no entren al vídeo llarg
    waits = [float(V['lines'][i].get('wait', 0)) for i in range(nL)]
    if gap <= 0 and not any(waits) and end is None and not any(l.get('tito') or l.get('tito_pre') for l in V['lines']): VOICE[0] = src; return T
    out = vdir / 'voz_p.wav'; a = load_audio(src); parts = []; new = []; acc = 0.0
    # Veu del Tito (20/12/2026): "tito_pre" (abans de la línia) i "tito" (just després) = fitxer d'àudio relatiu a vdir;
    # s'insereix a la pista de veu i la resta es desplaça (l'escena de la línia es queda en pantalla mentre parla el Tito).
    tclip = lambda f: load_audio(vdir / f)
    for i, s0 in enumerate(st):
        i0 = int(s0 * SR); i1 = int(st[i + 1] * SR) if i + 1 < len(st) else (int(end * SR) if end else len(a))
        L = V['lines'][i]
        if L.get('tito_pre'):
            c = tclip(L['tito_pre']); parts += [c, np.zeros(int(.12 * SR))]; acc += len(c) / SR + .12
        new.append(0.0 if i == 0 else s0 + acc); parts.append(a[i0:i1])
        if L.get('tito'):
            c = tclip(L['tito']); parts += [np.zeros(int(.15 * SR)), c]; acc += len(c) / SR + .15
        if i + 1 < len(st): w = gap + waits[i]; parts.append(np.zeros(int(w * SR))); acc += w
    x = np.concatenate(parts); wavfile.write(str(out), SR, (x * 32767).clip(-32767, 32767).astype(np.int16))
    VOICE[0] = out
    return dict(T, starts=new, total=(end if end else T['total']) + acc)


def voice_beats(vdir, starts, total):
    """Inici de cada frase dins de cada línia, a partir de les pauses reals de la veu (gratis, sense IA)."""
    r = subprocess.run(['ffmpeg', '-v', 'info', '-i', str(VOICE[0]), '-af', 'silencedetect=n=-35dB:d=0.12', '-f', 'null', '-'], capture_output=True, text=True)
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
    st = list(starts) + [total]
    return [[round(e - st[i], 3) for e in ends if st[i] + .2 < e < st[i + 1] - .4] for i in range(len(starts))]


def open_page(p, V, W, H):
    br = p.chromium.launch(executable_path=('/usr/bin/google-chrome' if __import__('os').path.exists('/usr/bin/google-chrome') else None), args=['--force-device-scale-factor=1', '--allow-file-access-from-files'])
    pg = br.new_page(viewport={'width': W, 'height': H})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
    pg.goto((ROOT / 'engine.html').as_uri()); pg.wait_for_timeout(300)
    pg.evaluate('V => { window.VIDEO = V; Motor.build(V); }', V)
    pg.wait_for_function('[...document.images].every(i => i.complete)', timeout=20000)
    if V.get('vertical'): pg.evaluate('Motor.probeV()')  # enquadrament vertical per pla (determinista)
    return br, pg, errs


def frame_times(t0, t1):
    return [t0 + i / FPS for i in range(int((t1 - t0) * FPS))]


def render_chunk(args):
    """Un treballador: renderitza els fotogrames [a, b) en un fitxer propi. Abans «escalfa» l'estat del HUD
    (recuperació) visitant només els fotogrames on canvia d'escena, així el resultat és idèntic al d'un sol procés."""
    V, W, H, times, a, b, out = args
    with sync_playwright() as p:
        br, pg, errs = open_page(p, V, W, H)
        # escalfa amb els inicis de línia anteriors al primer fotograma (també per a --range, --short i --stills,
        # que comencen a mig vídeo: sense això el HUD de recuperació desapareixia, 28/11/2026)
        t_first = times[a] if a < len(times) else times[-1]
        for s0 in V['starts']:
            if s0 < t_first - 1e-6:
                for tw in (max(0.0, s0 - 1 / FPS), s0): pg.evaluate(f'Motor.render({tw})')
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', str(out)], stdin=subprocess.PIPE)
        for i in range(a, b):
            pg.evaluate(f'Motor.render({times[i]})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=90))
            if (i - a) % 900 == 0: print(f'  [{a}-{b}] frame {i}', flush=True)
        ff.stdin.close(); ff.wait(); br.close()
    return errs[:5]


def build_short(vdir, name):
    """Shorts v2 (3/12/2026): muntatge propi. video.json → shorts[{name, hook, parts}] on parts barreja índexs de línia
    del vídeo llarg i ids de shorts_lines (veu generada al final de la mateixa crida). Crea videos/NNN/_<name>/ amb la seva
    pròpia veu tallada (sense silencis llargs, 0,25 s entre trossos; es manté el «wait» del compte enrere dels quiz)."""
    V = json.loads((vdir / 'video.json').read_text()); T = json.loads((vdir / 'timings.json').read_text())
    spec = next(x for x in V['shorts'] if x['name'] == name); st = T['starts']; a = load_audio(vdir / 'voz.mp3'); nL = len(V['lines'])
    ids = {x['id']: (nL + j, x) for j, x in enumerate(V.get('shorts_lines', []))}
    gap = float(spec.get('pausa', .25)); parts, lines, starts, cur = [], [], [], 0.0
    for k, p_ in enumerate(spec['parts']):
        if isinstance(p_, str): e, x = ids[p_]; ln = {'text': x['text'], 'scene': json.loads(json.dumps(x['scene']))}
        else: e = p_; ln = json.loads(json.dumps(V['lines'][p_]))
        ch = a[int(st[e] * SR):(int(st[e + 1] * SR) if e + 1 < len(st) else len(a))]
        nz = np.where(np.abs(ch) > .02)[0]
        if len(nz): ch = ch[max(0, nz[0] - int(.04 * SR)):min(len(ch), nz[-1] + int(.15 * SR))]
        starts.append(cur); parts.append(ch); cur += len(ch) / SR
        if k + 1 < len(spec['parts']): w = gap + float(ln.get('wait', 0)); parts.append(np.zeros(int(w * SR))); cur += w
        ln.pop('wait', None); lines.append(ln)
    x = np.concatenate(parts + [np.zeros(int(.35 * SR))]); sub = vdir / f'_{name}'; sub.mkdir(exist_ok=True)
    wavfile.write(str(sub / 'voz.wav'), SR, (x * 32767).clip(-32767, 32767).astype(np.int16))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(sub / 'voz.wav'), '-c:a', 'libmp3lame', '-b:a', '192k', str(sub / 'voz.mp3')], check=True)
    (sub / 'timings.json').write_text(json.dumps({'starts': starts, 'total': len(x) / SR}))
    (sub / 'video.json').write_text(json.dumps({'id': V['id'] + '_' + name, 'title': V.get('title', ''), 'short_title': V.get('short_title', ''), 'hud': V.get('hud'),
                                                 'pausa': 0, 'hook': spec.get('hook', ''), 'lines': lines}, ensure_ascii=False, indent=1))
    print(f'  {name}: {len(lines)} trossos, {len(x) / SR:.1f} s', flush=True)
    return sub


def main(argv=None):
    args = argv or sys.argv[1:]
    vdir = pathlib.Path(args[0]).resolve()
    if '--shortspec' in args:  # Short v2 amb muntatge propi → videos/NNN/<name>.mp4 (o stills still_<name>_<s>.png)
        k = args.index('--shortspec'); name = args[k + 1]; sub = build_short(vdir, name)
        main([str(sub), '--vert'] + [x for i, x in enumerate(args[1:], 1) if i not in (k, k + 1)])
        if (sub / 'short.mp4').exists() and '--stills' not in args: shutil.copy(sub / 'short.mp4', vdir / f'{name}.mp4'); print('OK', vdir / f'{name}.mp4')
        for f in sub.glob('still_v*.png'): shutil.copy(f, vdir / f.name.replace('still_v', f'still_{name}_'))
        return
    V = json.loads((vdir / 'video.json').read_text())
    if V.get('musica') and (vdir / V['musica']).exists(): MUSIC_OVR[0] = vdir / V['musica']
    T = paced(vdir, V, json.loads((vdir / 'timings.json').read_text()))
    V['starts'] = T['starts']; V['total'] = T['total'] + (.3 if '--vert' in args else 1.2)
    acts = [(V['starts'][x['at']], x['level']) for x in V.get('music_acts', []) if x['at'] < len(V['starts'])]
    for ln, b in zip(V['lines'], voice_beats(vdir, T['starts'], T['total'])): ln['scene']['_beats'] = b
    stills = [float(x) for x in args[args.index('--stills') + 1].split(',')] if '--stills' in args else None
    workers = int(args[args.index('--workers') + 1]) if '--workers' in args else max(1, min(4, os.cpu_count() or 1))
    short = None; seg = None
    if '--seg' in args:  # tros horitzontal: --seg <línia_ini> <línia_fi> <nom>
        k = args.index('--seg'); a, b, name = int(args[k + 1]), int(args[k + 2]), args[k + 3]
        st = T['starts'] + [T['total']]; t0, t1 = st[a], min(st[b + 1] + .4, T['total'] + 1.0)
        V.update(segStart=t0, segEnd=t1); seg = (t0, t1, name)
    if '--short' in args:
        k = args.index('--short'); a, b, hook, name = int(args[k + 1]), int(args[k + 2]), args[k + 3], args[k + 4]
        st = T['starts'] + [T['total']]
        t0, t1 = st[a], min(st[b + 1] + .5, T['total'] + 1.0)
        V.update(vertical=True, hook=hook, segStart=t0, segEnd=t1); short = (t0, t1, name)
        for ln in V['lines']:  # el Tito de cantonada sobra al Short: el de sota ja reacciona
            for scn in (ln['scene'], ln['scene'].get('then') or {}): scn.pop('tito', None)
    if '--vert' in args:  # tot el vídeo és un Short vertical (muntatge propi de build_short)
        V.update(vertical=True, segStart=0.0, segEnd=V['total']); short = (0.0, V['total'], 'short')
        for ln in V['lines']:
            for scn in (ln['scene'], ln['scene'].get('then') or {}): scn.pop('tito', None)
    W, H = (1080, 1920) if short else (1920, 1080)
    with sync_playwright() as p:
        br, pg, errs = open_page(p, V, W, H)
        if stills:
            for s in stills:
                tt = (short[0] + s) if short else s
                for s0 in V['starts']:  # escalfa l'estat del HUD com en el render de veritat
                    if s0 < tt - 1e-6:
                        for tw in (max(0.0, s0 - 1 / FPS), s0): pg.evaluate(f'Motor.render({tw})')
                pg.evaluate(f'Motor.render({tt})'); pg.screenshot(path=str(vdir / f"still_{'v' if short else ''}{s:g}.png"))
            br.close()
            if errs: print('ERRORS:', errs[:5])
            return
        # efectes de so de cada pla: escenes GSAP (o.sfx = [[tipus, segon local]]) i escenes de lloc/escàner (o.sfx(a, b) → esdeveniments)
        SCENE_SFX[:] = [tuple(x) for x in pg.evaluate("""() => window.__scenes.flatMap(s => { const pre = s.pre || 0; if (s.plan) s.plan(s.t1 - s.t0 + pre);
            return Array.isArray(s.sfx) ? s.sfx.map(([k, t]) => [k, t + s.t0 - pre]) : []; })""")]
        SH = pg.evaluate("window.__scenes.map(s => ({type: s.sc.type, t0: s.t0, t1: s.t1, ta: s.t0 - (s.pre || 0), tr: s.tr, ev: typeof s.sfx === 'function' ? s.sfx(s.t0 - (s.pre || 0), s.t1) : []}))")
        for s in SH:  # avís: plans llargs sense segon temps
            if s['t1'] - s['t0'] > 8 and s['type'] not in ('situacion', 'escaner', 'stats', 'endcard', 'encaje', 'holograma', 'archivo', 'nucleo', 'quiz', 'termomapa', 'tiritona'): print(f"  AVÍS: pla de {s['t1'] - s['t0']:.1f} s ({s['type']} a {s['t0']:.1f} s): parteix-lo amb scene.then")
        if short: SCENE_SFX.append(('thump', short[0] + .03))  # cop d'entrada del Short
        br.close()
    cut = short or seg
    t0, t1 = (cut[0], cut[1]) if cut else (0.0, V['total'])
    rng_ = None
    if '--range' in args:   # tros de prova amb so: --range 50 62 → clip.mp4
        k = args.index('--range'); t0, t1 = float(args[k + 1]), float(args[k + 2]); rng_ = 'clip'
    silent = vdir / ('silent_short.mp4' if short else 'silent.mp4')
    out = vdir / (f'{cut[2]}.mp4' if cut else (f'{rng_}.mp4' if rng_ else 'video.mp4'))
    if '--audio' in args and silent.exists():  # només refà el so (el vídeo mut ja hi és)
        mix(vdir, SH, t1 - t0, t0, silent, out, acts, bool(short)); print('OK', out); return
    times = frame_times(t0, t1); N = len(times); n = max(1, min(workers, N // 60 or 1))
    bounds = [N * k // n for k in range(n + 1)]
    with tempfile.TemporaryDirectory() as td:
        parts = [pathlib.Path(td) / f'p{k}.mp4' for k in range(n)]
        jobs = [(V, W, H, times, bounds[k], bounds[k + 1], parts[k]) for k in range(n)]
        print(f'  render: {N} fotogrames amb {n} treballadors', flush=True)
        if n == 1: errs = render_chunk(jobs[0])
        else:
            with ProcessPoolExecutor(n, mp_context=mp.get_context('spawn')) as ex: errs = sum(ex.map(render_chunk, jobs), [])
        (pathlib.Path(td) / 'list.txt').write_text(''.join(f"file '{x}'\n" for x in parts))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(pathlib.Path(td) / 'list.txt'), '-c', 'copy', str(silent)], check=True)
    if errs: print('ERRORS JS:', errs[:5])
    mix(vdir, SH, t1 - t0, t0, silent, out, acts, bool(short))
    print('OK', out)


if __name__ == '__main__':
    main()
