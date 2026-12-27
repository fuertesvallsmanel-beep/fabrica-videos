# portada vertical en estil tinta: python3 portada_tinta.py 4.7 "NUNCA TE" "TAPES ASÍ" sortida.jpg --tinta
import sys
from playwright.sync_api import sync_playwright
from full import serve,obre
JS='''([a,b])=>{const m=s=>Math.min(250,1990/(s.length+.6)),d=document.createElement('div');d.style.cssText='position:absolute;left:0;right:0;top:110px;z-index:99;text-align:center;font-family:Brico;font-weight:800;font-stretch:76%;line-height:.98;letter-spacing:-2px;transform:rotate(-3deg)';d.innerHTML=`<div style="font-size:${m(a)}px;color:#fff;-webkit-text-stroke:40px #1A0F33;paint-order:stroke fill">${a}</div><div style="font-size:${m(b)}px;color:#FFD60A;-webkit-text-stroke:40px #1A0F33;paint-order:stroke fill;margin-top:6px">${b}</div>`;document.getElementById('v').appendChild(d)}'''
with sync_playwright() as p:
    b,g,e=obre(p,serve(),0,'&ns=1&net=1');g.evaluate(f'seek({sys.argv[1]})');g.evaluate(JS,[sys.argv[2],sys.argv[3]]);g.screenshot(path=sys.argv[4],type='jpeg',quality=92);b.close();print(e[:2])
