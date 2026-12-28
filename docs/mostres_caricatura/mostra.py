"""Mostres d'estil caricatura per als llargs (28/12/2026). python3 mostra.py <A|B|C> <sortida.png> [fons.png]"""
import sys,math,random,pathlib,base64
from playwright.sync_api import sync_playwright
V,OUT=sys.argv[1],sys.argv[2]; FONS=sys.argv[3] if len(sys.argv)>3 else None; INK='#1a0f2e'; LW=11; R=random.Random(4); N=[0]
RIC=V in 'BCD'
def cr(P,closed=True,t=.5):   # corba suau per punts
    n=len(P); d=f'M{P[0][0]:.1f} {P[0][1]:.1f}'; rg=range(n if closed else n-1)
    for i in rg:
        p0,p1,p2,p3=(P[(i-1)%n] if closed or i>0 else P[0]),P[i],P[(i+1)%n],(P[(i+2)%n] if closed or i+2<n else P[-1])
        t_=1/6; d+=f'C{p1[0]+(p2[0]-p0[0])*t_:.1f} {p1[1]+(p2[1]-p0[1])*t_:.1f} {p2[0]-(p3[0]-p1[0])*t_:.1f} {p2[1]-(p3[1]-p1[1])*t_:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d+('Z' if closed else '')
def ln(d,c=INK,w=LW,o=1): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}"/>'
def peca(d,base,ombra,rim=None,w=LW,sh=(26,-20),rm=(-13,6),extra=''):
    N[0]+=1; k=f'k{N[0]}'; s=f'<clipPath id="{k}"><path d="{d}"/></clipPath>'
    if RIC and rim: s+=f'<g clip-path="url(#{k})"><path d="{d}" fill="{rim}"/><g transform="translate({rm[0]} {rm[1]})"><g clip-path="url(#{k})"><path d="{d}" fill="{ombra}"/><path d="{d}" fill="{base}" transform="translate({sh[0]} {sh[1]})"/></g></g>{extra}</g>'
    else: s+=f'<g clip-path="url(#{k})"><path d="{d}" fill="{ombra}"/><path d="{d}" fill="{base}" transform="translate({sh[0]*.55} {sh[1]*.55})"/>{extra}</g>'
    return s+(ln(d,w=w) if w else '')
def cer(x,y,r,ry=None): ry=ry or r; return f'M{x-r} {y}a{r} {ry} 0 1 0 {2*r} 0a{r} {ry} 0 1 0 {-2*r} 0Z'
def gota(x,y,s=1,r=0): return f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0 -34C18 -8 24 8 20 22C13 40 -13 40 -20 22C-24 8 -18 -8 0 -34Z" fill="#7fdcff" stroke="{INK}" stroke-width="{8/s}"/><path d="M-9 12Q-9 24 2 27" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
def ull(x,y,r,px,py,pr,lid=0,pell='#fff',baix=0,pf=None):
    N[0]+=1; k=f'u{N[0]}'; s=f'<clipPath id="{k}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#{k})"><circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>'
    if RIC: s+=f'<path d="{cer(x,y,r)}M{x-r-20} {y-r-40}h{2*r+40}v{2*r+80}h{-2*r-40}Z" fill="#cdbfe6" fill-rule="evenodd" transform="translate(-7 12)"/>'
    s+=f'<circle cx="{x+px}" cy="{y+py}" r="{pr}" fill="{INK}"/><circle cx="{x+px-pr*.32}" cy="{y+py-pr*.36}" r="{pr*.32}" fill="#fff"/>'
    if lid: yl=y-r+2*r*lid; s+=f'<path d="M{x-r-9} {y-r-9}H{x+r+9}V{yl}Q{x} {yl+14} {x-r-9} {yl}Z" fill="{pell}"/>'+ln(f'M{x-r-5} {yl}Q{x} {yl+14} {x+r+5} {yl}',w=LW)
    if baix: yb=y+r-2*r*baix; s+=f'<path d="M{x-r-9} {y+r+9}H{x+r+9}V{yb}Q{x} {yb-14} {x-r-9} {yb}Z" fill="{pell}"/>'+ln(f'M{x-r-5} {yb}Q{x} {yb-14} {x+r+5} {yb}',w=LW*.8)
    return s+'</g>'+ln(cer(x,y,r))
# ───── TITO caricatura ─────
SK,SKs,SKr='#f7bd93','#e2946b','#fff1a8'; TE,TEs,TEr='#ff3d5e','#c91f49','#ffd06b'; HA,HAs,HAr='#33201a','#1d110f','#7a4c2c'
def tito():
    s=''
    # mànega de l'àcid (per darrere)
    man='M1000 850C1010 985 900 1010 905 1110'; s+=ln(man,w=66)+ln(man,'#2fae5a',44)+ln('M989 852C999 978 890 1005 893 1100','#7be08f',9)
    s+=peca('M196 1100C204 930 290 838 436 806L500 786C520 822 640 822 664 786L728 806C868 836 930 930 940 1100Z',TE,TEs,TEr,extra=ln('M330 1100C322 1030 332 985 352 948',TEs,9)+ln('M808 1100C818 1030 806 990 786 952',TEs,9))
    s+=peca('M496 660L494 790C520 838 644 838 670 790L668 660Z',SK,SKs,SKr,extra=f'<path d="M480 690C540 770 640 768 690 690V640H480Z" fill="{SKs}"/>')
    s+=peca('M470 792C500 868 664 868 694 792L664 782C640 822 520 822 500 782Z',TEs,'#a01238',None,w=LW)
    s+=ln('M446 812L556 1012',INK,32)+ln('M446 812L556 1012','#ffd21f',15)+ln('M718 812L608 1012',INK,32)+ln('M718 812L608 1012','#ffd21f',15)
    s+=f'<g transform="translate(582 1040) rotate(-3)"><rect x="-92" y="-46" width="184" height="120" rx="18" fill="#fff" stroke="{INK}" stroke-width="{LW}"/><path d="M-86 -22V-28Q-86 -40 -74 -40H74Q86 -40 86 -28V-8H-86Z" fill="#2f5bff"/><text x="0" y="46" text-anchor="middle" font-family="Brico" font-weight="800" font-size="52" fill="{INK}">TITO</text></g>'
    s+='<!--cap-->'
    # orelles
    for x,m in ((340,1),(826,-1)):
        s+=peca(cr([(x-6*m,392),(x-46*m,398),(x-60*m,452),(x-38*m,512),(x+4*m,520),(x+24*m,460)]),SK,SKs,SKr if m<0 else None)+ln(f'M{x-34*m} 430Q{x-2*m} 432 {x-18*m} 478',SKs if RIC else INK,8)
    cap='M350 420C338 250 440 168 584 168C728 168 828 250 816 420C820 500 808 560 786 610C756 700 690 756 584 757C478 756 410 700 380 610C358 560 346 500 350 420Z'
    s+=peca(cap,SK,SKs,SKr,sh=(30,-26),extra=f'<ellipse cx="418" cy="592" rx="42" ry="26" fill="#ff7d6e" opacity=".45"/><ellipse cx="752" cy="592" rx="40" ry="25" fill="#ff7d6e" opacity=".45"/>')
    # boca
    bo='M462 632C520 598 648 598 706 634C726 690 668 738 584 738C500 738 444 690 462 632Z'
    N[0]+=1; s+=f'<clipPath id="bo"><path d="{bo}"/></clipPath><g clip-path="url(#bo)"><path d="{bo}" fill="#5a0c24"/><path d="M440 590H730V650C660 664 506 664 440 650Z" fill="#fff"/>{ln("M528 600V660M584 600V662M640 600V660",INK,6)}<ellipse cx="596" cy="742" rx="84" ry="46" fill="#ff6b81"/>{ln("M596 706V742","#c93a58",7)}</g>'+ln(bo)
    # ulls
    s+=ull(494,462,98,36,16,25)+ull(682,462,98,36,16,25)
    s+=peca('M566 536C566 506 624 504 640 532C652 562 622 584 594 578C574 574 566 558 566 536Z',SK,SKs,SKr,w=0)+ln('M572 530C586 500 632 506 642 538C650 566 616 586 590 576')
    s+='<!--cabell-->'
    # cabell
    s+=peca('M334 436C300 300 322 176 446 126C520 84 652 74 730 116C770 84 850 86 884 142C856 134 836 146 830 168C868 236 862 356 832 436C828 384 812 346 782 318C700 344 560 338 470 296C440 330 392 352 366 366C352 388 342 410 334 436Z',HA,HAs,HAr,sh=(20,-16),extra=ln('M438 196C500 150 610 138 690 158',HAr if RIC else '#6b4632',16)+ln('M500 228C560 200 630 194 684 202',HAr if RIC else '#6b4632',11))
    # ulleres de treball al front
    s+=ln('M330 300C420 250 748 250 838 300',INK,58)+ln('M330 300C420 250 748 250 838 300','#ff9d1c',36)
    for x in (492,680):
        s+=peca(cer(x,262,80),'#4b5598','#343b75','#8f9be0')+f'<clipPath id="g{x}"><circle cx="{x}" cy="262" r="54"/></clipPath><g clip-path="url(#g{x})"><circle cx="{x}" cy="262" r="54" fill="#12a06c"/><path d="M{x-60} 262Q{x-20} 236 {x+10} 262T{x+60} 258V200H{x-60}Z" fill="#39e29a"/>{ln(f"M{x-28} 256L{x+2} 222M{x-6} 268L{x+26} 230","#fff",11)}</g>'+ln(cer(x,262,54),w=9)
    s+=ln('M572 262H600',INK,26)
    # celles
    s+=f'<path d="M392 352C420 322 494 326 546 372C552 388 540 398 526 392C480 362 432 366 408 380C390 384 382 368 392 352Z" fill="{HA}" stroke="{INK}" stroke-width="7"/><path d="M776 352C748 322 674 326 622 372C616 388 628 398 642 392C688 362 736 366 760 380C778 384 786 368 776 352Z" fill="{HA}" stroke="{INK}" stroke-width="7"/>'
    s+='<!--/cap-->'
    s+=gota(296,300,1.25,-24)+gota(918,300,1.35,22)+gota(262,420,.9,-34)+gota(944,430,.95,30)
    # braç, guant i pistola
    s+=peca('M930 906C966 890 1010 868 1040 838L1090 890C1050 934 990 968 936 990Z',SK,SKs,SKr)
    s+=f'<path d="M740 838C836 832 930 862 984 908C980 948 962 988 934 1022C880 1024 812 1006 752 966Z" fill="{TE}"/><path d="M816 998C856 984 906 984 944 1000L934 1022C894 1024 852 1014 816 998Z" fill="{TEs}"/>'+ln('M786 832C862 838 938 868 984 908C980 948 962 988 934 1022C894 1024 852 1014 816 998')+ln('M962 930C954 958 944 982 930 1002',TEs,8)
    s+=peca('M1012 716L1196 676L1212 748L1028 790Z','#cfd8f5','#94a1d0','#ffffff')+peca('M1186 654L1258 632L1284 760L1206 768Z','#ff9d1c','#d06f00','#ffe08a')
    gu='M1002 760C1010 722 1060 712 1100 722C1150 716 1172 748 1164 782C1176 812 1160 846 1130 856C1112 884 1070 890 1046 876C1010 872 986 830 1002 760Z'
    s+=peca('M984 850L1052 800L1108 876L1040 934C1010 926 990 890 984 850Z','#ffd21f','#e09a00','#fff6a0')+peca(gu,'#ffd21f','#e09a00','#fff6a0')+ln('M1102 724C1080 748 1082 764 1092 776M1164 782C1128 772 1108 776 1092 790M1130 856C1126 830 1112 822 1092 826',w=9)
    ac='M1262 690C1290 690 1300 712 1292 742C1300 772 1286 800 1274 786C1262 776 1268 752 1262 742Z'; s+=peca(ac,'#b9f01e','#7dc400','#f2ffb0',w=9)+peca('M1276 822C1290 842 1290 862 1276 864C1262 862 1262 842 1276 822Z','#b9f01e','#7dc400',None,w=8)
    return s
def titoO():   # el mateix cos i braç, amb la cara del Tito de sempre: cara llarga, ulls ametllats, nas de perfil
    b=tito(); i=b.index('<!--cap-->'); j=b.index('<!--/cap-->'); s=f'<path d="M346 300H824C836 380 826 420 806 446H362C342 420 334 380 346 300Z" fill="{HAs}"/>'
    for x,m in ((372,1),(792,-1)): s+=peca(cr([(x-6*m,420),(x-40*m,418),(x-54*m,466),(x-36*m,524),(x+4*m,534),(x+24*m,476)]),SK,SKs,SKr if m<0 else None)+ln(f'M{x-30*m} 450Q{x-2*m} 452 {x-16*m} 492',SKs,8)
    s+=peca('M388 400C372 250 452 176 582 176C712 176 792 250 776 400C782 500 762 590 716 664C680 726 636 772 582 772C528 772 484 726 448 664C402 590 382 500 388 400Z',SK,SKs,SKr,sh=(28,-24),extra='<ellipse cx="452" cy="590" rx="36" ry="22" fill="#ff7d6e" opacity=".4"/><ellipse cx="714" cy="590" rx="34" ry="21" fill="#ff7d6e" opacity=".4"/>')
    bo='M494 648C540 626 624 626 668 650C680 694 636 730 582 730C526 730 484 694 494 648Z'; s+=f'<clipPath id="bo2"><path d="{bo}"/></clipPath><g clip-path="url(#bo2)"><path d="{bo}" fill="#5a0c24"/><path d="M470 610H700V664C640 676 530 676 470 664Z" fill="#fff"/><ellipse cx="590" cy="734" rx="64" ry="34" fill="#ff6b81"/></g>'+ln(bo)
    for x in (492,672):
        N[0]+=1; e=f'M{x-74} 470C{x-50} 408 {x+50} 408 {x+74} 470C{x+48} 520 {x-48} 520 {x-74} 470Z'; s+=f'<clipPath id="o{N[0]}"><path d="{e}"/></clipPath><path d="{e}" fill="#fff"/><g clip-path="url(#o{N[0]})"><path d="{e}" fill="#cdbfe6"/><path d="{e}" fill="#fff" transform="translate(4 16)"/><circle cx="{x+26}" cy="472" r="35" fill="#7a4624"/><circle cx="{x+26}" cy="472" r="19" fill="{INK}"/><circle cx="{x+15}" cy="459" r="11" fill="#fff"/></g>'+ln(e,w=9)+ln(f'M{x-76} 470C{x-50} 406 {x+50} 406 {x+76} 470',w=15)
    s+=ln('M592 470C598 520 624 546 626 572C622 596 584 600 566 588',INK,10)
    s+=b[b.index('<!--cabell-->'):j].replace('<!--cabell-->','')
    return b[:i]+s+b[j:]
# ───── XICLET caricatura ─────
def xiclet():
    P,Ps,Pr,Pc='#ff6fb1','#dc3f8b','#ffe3a0','#ff9fcd'; cx,cy=1570,700; s=''
    for x in (1490,1648): s+=peca(f'M{x-26} 880L{x-24} 968H{x+24}L{x+26} 880Z',P,Ps,Pr)+peca(cr([(x-58,1004),(x-40,964),(x+14,956),(x+52,976),(x+54,1006),(x,1014)]),Ps,'#b52a70',None)
    for m in (-1,1):   # braços en gerra
        d=f'M{cx+m*236} 712C{cx+m*338} 742 {cx+m*330} 836 {cx+m*222} 846'; s+=ln(d,INK,76)+ln(d,P if m<0 else (Ps if not RIC else P),54)
    pts=[];n=26
    for i in range(n):
        a=2*math.pi*i/n; k=1+.045*math.sin(3*a+1)+.035*math.sin(5*a+.4); pts.append((cx+262*k*math.cos(a),cy-218*k*math.sin(a)*(1 if math.sin(a)>0 else .93)))
    co=cr(pts,t=1); 
    f=ln(f'M{cx+120} {cy+118}Q{cx+168} {cy+130} {cx+196} {cy+96}',Ps,10)+ln(f'M{cx-206} {cy+70}Q{cx-180} {cy+110} {cx-138} {cy+112}',Ps,10)+f'<ellipse cx="{cx-150}" cy="{cy+52}" rx="40" ry="24" fill="#ff3d8b" opacity=".45"/><ellipse cx="{cx+168}" cy="{cy+52}" rx="38" ry="23" fill="#ff3d8b" opacity=".45"/>'
    s+=peca(co,P,Ps,Pr,sh=(34,-30),extra=f+ln(f'M{cx+92} {cy-168}Q{cx+168} {cy-142} {cx+204} {cy-86}','#fff',20,.95)+ln(f'M{cx+222} {cy-48}V{cy-42}','#fff',20,.95))
    # àcid que li regalima sense fer-li res
    a=f'M{cx-196} {cy-140}C{cx-170} {cy-236} {cx-40} {cy-262} {cx+40} {cy-232}C{cx+92} {cy-214} {cx+96} {cy-170} {cx+74} {cy-150}C{cx+58} {cy-138} {cx+44} {cy-152} {cx+40} {cy-172}C{cx+30} {cy-186} {cx+10} {cy-184} {cx+4} {cy-168}C{cx} {cy-146} {cx-26} {cy-146} {cx-32} {cy-166}C{cx-40} {cy-186} {cx-66} {cy-182} {cx-76} {cy-160}C{cx-84} {cy-120} {cx-88} {cy-96} {cx-112} {cy-98}C{cx-136} {cy-100} {cx-132} {cy-130} {cx-140} {cy-146}C{cx-150} {cy-158} {cx-164} {cy-150} {cx-172} {cy-134}C{cx-180} {cy-118} {cx-200} {cy-122} {cx-196} {cy-140}Z'
    e=ull(cx-92,cy-24,84,-32,16,23,.44,P,.0)+ull(cx+76,cy-24,84,-32,16,23,.44,P,.0)
    s+=e+peca(a,'#b9f01e','#7dc400','#f4ffc0',sh=(8,-10),extra=ln(f'M{cx-120} {cy-190}Q{cx-60} {cy-226} {cx+6} {cy-220}','#f4ffc0',13))
    s+=f'<path d="M{cx-182} {cy-116}C{cx-150} {cy-142} {cx-80} {cy-136} {cx-34} {cy-108}L{cx-38} {cy-86}C{cx-86} {cy-110} {cx-140} {cy-112} {cx-176} {cy-94}Z" fill="#8c1450" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><path d="M{cx+16} {cy-132}C{cx+50} {cy-184} {cx+126} {cy-186} {cx+168} {cy-138}L{cx+154} {cy-122}C{cx+116} {cy-156} {cx+66} {cy-152} {cx+34} {cy-116}Z" fill="#8c1450" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    s+=ln(f'M{cx-90} {cy+104}C{cx-40} {cy+136} {cx+60} {cy+132} {cx+104} {cy+74}')+ln(f'M{cx+86} {cy+62}Q{cx+112} {cy+64} {cx+122} {cy+88}')
    for m in (-1,1): # mans als malucs
        x=cx+m*214; s+=peca(cr([(x+m*30,cy+118),(x-m*8,cy+110),(x-m*44,cy+128),(x-m*50,cy+158),(x-m*20,cy+178),(x+m*26,cy+176),(x+m*46,cy+148)]),P,Ps,Pr if m>0 else None)+ln(f'M{x-m*42} {cy+138}L{x-m*8} {cy+142}M{x-m*36} {cy+160}L{x-m*4} {cy+160}',w=8)
    return s
# ───── fons ─────
def anell(cx,cy,rx,ry,k,amp,ph,n=120):
    P=[]
    for i in range(n):
        a=2*math.pi*i/n; w=ph+.55*math.sin(2*a+ph)+.3*math.sin(3*a-ph*2); f=abs(math.sin(a*k/2+w)); g=1-amp*(1-f)**1.6; P.append((cx+rx*g*math.cos(a),cy+ry*g*math.sin(a)))
    return P
def pilor(x,y,s):
    r=cr([(x+s*1.5*math.cos(a)*(1+.03*math.sin(3*a)),y+s*1.42*math.sin(a)) for a in [i/24*2*math.pi for i in range(24)]],t=1); st=cr([(x+(s*.34 if i%2 else s*.13)*math.cos(i/18*2*math.pi),y+(s*.34 if i%2 else s*.13)*math.sin(i/18*2*math.pi)) for i in range(18)],t=.9)
    e=''.join(ln(f'M{x+s*.42*math.cos(a)} {y+s*.42*math.sin(a)}Q{x+s*.75*math.cos(a+.08)} {y+s*.75*math.sin(a+.08)} {x+s*(1.0+.12*(i%2))*math.cos(a)} {y+s*(1.0+.12*(i%2))*math.sin(a)}','#b81f45',8) for i,a in enumerate([j/11*2*math.pi+.2 for j in range(11)]))
    return peca(r,'#ff5f73','#d8344f','#ffb0a0' if RIC else None,extra=e+ln(f'M{x-s*.9} {y-s*.86}Q{x-s*.3} {y-s*1.28} {x+s*.4} {y-s*1.2}','#ffc2bd',14))+f'<path d="{st}" fill="#3a0718" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
def rètol(x,y): return f'<g transform="translate({x} {y}) rotate(-3)"><path d="M-70 -110V-60M70 -110V-60" stroke="{INK}" stroke-width="9"/><rect x="-128" y="-64" width="256" height="84" rx="16" fill="#1fa95a" stroke="{INK}" stroke-width="{LW}"/><text x="0" y="1" text-anchor="middle" font-family="Brico" font-weight="800" font-size="58" fill="#fff">SALIDA</text></g>'
def bass(x,y,w,h,seed=1):
    q=random.Random(seed); P=[(x+w*math.cos(a)*(1+q.uniform(-.09,.09)),y+h*math.sin(a)*(1+q.uniform(-.12,.12))) for a in [i/16*2*math.pi for i in range(16)]]
    return peca(cr(P,t=1),'#b9f01e','#7dc400','#f4ffc0' if RIC else None,sh=(4,-14),w=LW if not RIC else 9,extra=ln(f'M{x-w*.55} {y-h*.28}Q{x-w*.2} {y-h*.62} {x+w*.2} {y-h*.56}','#f4ffc0',11))+''.join(peca(cer(x+w*q.uniform(-.6,.6),y+h*q.uniform(-.3,.45),q.uniform(9,20)),'#e4ff8a','#a8e020',None,w=6) for _ in range(5))
def fonsA():
    s='<rect width="1920" height="1080" fill="#ff9aa6"/>'; c=(1130,350)
    for i,(k,col) in enumerate(((1.0,'#ff8595'),(.68,'#f76f86'),(.44,'#e95b7a'))):
        d=cr(anell(*c,1330*k,860*k,11,.2,.4+i*.9),t=1); s+=f'<path d="{d}" fill="{col}"/>'+ln(d,'#c93a5f',9)
    s+=rètol(1130,150)+pilor(1130,350,112)
    t='M-20 900C260 830 620 826 960 838C1300 848 1640 838 1940 868V1100H-20Z'; s+=f'<path d="{t}" fill="#ffb3a6"/>'+ln(t,'#c93a5f',LW)+ln('M120 960Q260 940 380 962M1240 900Q1300 890 1350 902M1040 1010Q1120 996 1190 1012','#f08a86',10)
    return s+bass(1590,1000,400,58,3)
def fonsB():
    s='<rect width="1920" height="1080" fill="#7c1747"/>'; c=(1130,350); q=random.Random(8)
    cols=['#8e1c4e','#a82457','#c02f60','#d43c69','#e24b74','#c9346a','#a02361']; ks=[1.28,1.0,.78,.6,.45,.335,.245]
    for i,k in enumerate(ks):
        P=anell(*c,1250*k,830*k,12,.24,.5+i*.8,150); d=cr(P,t=1); N[0]+=1; id_=f'a{N[0]}'
        s+=f'<clipPath id="{id_}"><path d="{d}"/></clipPath><g filter="url(#om)"><path d="{d}" fill="{cols[i]}"/></g><g clip-path="url(#{id_})"><path d="{d}" fill="none" stroke="#ff9aa0" stroke-opacity=".55" stroke-width="{34*k+6:.0f}"/><path d="{d}" fill="none" stroke="{cols[i]}" stroke-width="{34*k+6:.0f}" transform="translate({9*k:.1f} {16*k:.1f})"/>'
        k2=(ks[i+1]/k if i+1<len(ks) else .5)
        for j in range(0,150,5):   # plecs i venes
            x,y=P[j]; dx,dy=c[0]-x,c[1]-y; l=q.uniform(.25,.8)*(1-k2); w=q.uniform(-.05,.05)
            s+=ln(f'M{x+dx*.05:.0f} {y+dy*.05:.0f}Q{x+dx*l*.6-dy*w:.0f} {y+dy*l*.6+dx*w:.0f} {x+dx*l:.0f} {y+dy*l:.0f}',('#6d123f','#ff8f9b','#7a1546')[j//5%3],max(3,9*k),(.6,.35,.5)[j//5%3])
        for _ in range(int(10*k)+3):
            a=q.uniform(0,6.28); rr=q.uniform(k2+.08,.9); x,y=c[0]+1250*k*rr*math.cos(a),c[1]+830*k*rr*math.sin(a); e=14*k*q.uniform(.6,1.5); s+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{e*1.5:.0f}" ry="{e:.0f}" fill="#5e0f38" opacity=".45"/><path d="M{x-e:.0f} {y-e*.5:.0f}Q{x:.0f} {y-e*1.4:.0f} {x+e:.0f} {y-e*.5:.0f}" stroke="#ffa9a9" stroke-width="{max(2.5,5*k):.1f}" fill="none" stroke-linecap="round" opacity=".7"/>'
        s+='</g>'+ln(d,'#3d0a2c',max(5,10*k),.9)
    s+=f'<ellipse cx="1130" cy="350" rx="430" ry="330" fill="url(#lu)"/>'+rètol(1130,150)+pilor(1130,350,112)
    # gotes que pengen del sostre
    for x,l,w in ((90,210,40),(230,120,28),(980,70,22),(1420,96,26),(1700,190,40),(1830,300,52)): s+=peca(f'M{x-w*1.7} -20C{x-w*.8} {l*.3} {x-w*.5} {l*.6} {x-w*.55} {l-20}C{x-w*.5} {l+26} {x+w*.5} {l+26} {x+w*.55} {l-20}C{x+w*.5} {l*.6} {x+w*.8} {l*.3} {x+w*1.7} -20Z','#b32a5c','#7c1747','#ff9aa0',w=9,extra=ln(f'M{x+w*.2} {l*.5}V{l*.75}','#ffc4c0',8))
    t='M-20 896C260 822 620 818 960 832C1300 842 1640 832 1940 862V1100H-20Z'; s+=peca(t,'#f2727f','#c23b62','#ffc0a0',sh=(0,26),w=10,extra=''.join(ln(f'M{x} {y}Q{x+w*.5} {y-16} {x+w} {y+4}',('#b32f5a','#ff9c98')[i%2],(9,7)[i%2],.8) for i,(x,y,w) in enumerate((q.uniform(0,1850),q.uniform(880,1070),q.uniform(70,230)) for _ in range(34))))
    return s+bass(1590,1002,410,60,3)+bass(1190,960,90,18,6)
def davantB():   # plecs foscos en primer terme i vinyeta
    return '<path d="M1935 1100V640C1880 700 1870 800 1888 880C1840 940 1800 1010 1790 1100Z" fill="#4a0d34" stroke="#2a0620" stroke-width="10"/><path d="M-20 1100V700C40 760 60 850 40 930C90 980 120 1040 130 1100Z" fill="#4a0d34" stroke="#2a0620" stroke-width="10"/><rect width="1920" height="1080" fill="url(#vi)"/>'
def bombolles():
    q=random.Random(12); s=''
    for x,y,r in ((1262,905,17),(1228,850,10),(1300,930,9),(1236,770,7),(1880,820,15),(1862,740,9),(1892,660,12),(1846,560,8),(1880,470,16),(1400,420,9),(1366,470,14),(1790,430,10)): s+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="#d9ff66" fill-opacity=".35" stroke="{INK if not RIC else "#eaffa8"}" stroke-width="{5 if not RIC else 4}"/><path d="M{x-r*.45:.0f} {y-r*.1:.0f}Q{x-r*.4:.0f} {y-r*.5:.0f} {x:.0f} {y-r*.52:.0f}" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return s
ombra=lambda x,y,w,h,o: f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="#4a0d34" opacity="{o}"/>'
defs='<defs><filter id="om" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#2a0420" flood-opacity=".75"/></filter><radialGradient id="lu"><stop offset="0" stop-color="#ffd59a" stop-opacity=".65"/><stop offset="1" stop-color="#ffb08a" stop-opacity="0"/></radialGradient><radialGradient id="vi" cx=".56" cy=".5" r=".78"><stop offset=".55" stop-color="#1a0424" stop-opacity="0"/><stop offset="1" stop-color="#1a0424" stop-opacity=".72"/></radialGradient></defs>'
if V=='A': cos=fonsA()+ombra(1590,1012,220,22,.3)+xiclet()+bombolles()+tito()
elif V in 'BC': cos=fonsB()+ombra(1590,1012,240,26,.45)+xiclet()+bombolles()+(tito() if V=='B' else titoO())+davantB()
else: cos=f'<image href="data:image/png;base64,{base64.b64encode(open(FONS,"rb").read()).decode()}" width="1920" height="1080" preserveAspectRatio="xMidYMid slice"/>'+ombra(1590,1008,260,30,.4)+bass(1590,1000,380,52,3)+xiclet()+tito()+'<rect width="1920" height="1080" fill="url(#vi)" opacity=".7"/>'
RT=pathlib.Path(__file__).resolve().parents[2]; f=next(iter(list(RT.glob('**/*ricolage*.woff2'))+list(RT.glob('**/*ricolage*.ttf'))),None); ff=f"@font-face{{font-family:Brico;src:url(data:font/{f.suffix[1:]};base64,{base64.b64encode(f.read_bytes()).decode()});font-weight:200 800}}" if f else ''
html=f'<style>{ff}body{{margin:0;background:#000}}</style><svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080">{defs}{cos}</svg>'
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1920,'height':1080}); g.set_content(html); g.evaluate('document.fonts.load("800 50px Brico")'); g.wait_for_timeout(300); g.screenshot(path=OUT); b.close()
print('fet',OUT,f)
