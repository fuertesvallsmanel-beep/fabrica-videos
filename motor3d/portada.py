"""Portades verticals dels Shorts (1080×1920): un fotograma bo del mateix Short sense rètols ni subtítols + títol gran.
python3 motor3d/portada.py [clau,clau…]   → videos/<tanda>/<clau>/portada.jpg i full a /tmp/portades.jpg.  Llista: PORT (tanda, clau): (pla, fracció del pla, línia1, línia2, y)"""
import sys,json,subprocess,pathlib; sys.path.insert(0,str(pathlib.Path(__file__).parent)); import render3d as R
from playwright.sync_api import sync_playwright
A,B,C_='S02-aguanta','S04-gener','S05-especials'
PORT={(C_,'dosadn'):('dues meitats',.6,'¿DOS PERSONAS','EN UNA?',60),(C_,'doomsday'):('un poder',.45,'¿SUPERPODERES?','MALA IDEA',50),(A,'pis'):('no arribo',.7,'¿REVIENTA','TU VEJIGA?'),(A,'avion'):('crit',.38,'SIN','PARACAÍDAS'),(A,'chicle'):('bola',.8,'¿7 AÑOS','DENTRO?'),(A,'picante'):('crit',.38,'¿TE QUEMA','DE VERDAD?'),(A,'caca'):('extrem',.7,'¿Y SI TE LA','AGUANTAS?'),(A,'estornudo'):('tapes',.7,'NUNCA','HAGAS ESTO'),(A,'organos'):('tauler',.8,'¿CUÁNTOS','TE SOBRAN?'),(A,'pastilla'):('enganxada',.7,'SIN AGUA','= ATASCADA'),(A,'caida'):('cau',.5,'¿POR QUÉ','TE CAES?',1290),(A,'rayo'):('parpelleig',.5,'¿SOBREVIVES','A UN RAYO?'),(A,'uvas'):('boca plena',.7,'12 UVAS','12 SEGUNDOS…'),
(B,'resaca'):('cap',.7,'¿QUÉ ES','LA RESACA?'),(B,'gases'):('aguanta',.7,'¿ADÓNDE VA','ESE GAS?'),(B,'hipo'):('hip',.38,'¡HIP!','¿POR QUÉ?'),(B,'congelado'):('llamp',.6,'CEREBRO','CONGELADO'),(B,'pierna'):('toca',.7,'¿Y MI','PIERNA?'),(B,'crujir'):('crac',.6,'¿TE DA','ARTRITIS?'),(B,'unas'):('rosega',.7,'MIRA LO','QUE COMES'),(B,'codo'):('descarrega',.6,'¿POR QUÉ','DUELE TANTO?'),(B,'mosquito'):('picada',.7,'TE ESTÁ','BEBIENDO'),(B,'hisopo'):('hisop',.7,'DEJA DE','HACER ESTO'),(B,'respirar'):('angoixa',.7,'¿CUÁNTO','AGUANTAS?'),(B,'bostezo'):('mira',.7,'NO VALE','BOSTEZAR'),(B,'cebolla'):('plora',.7,'LA CEBOLLA','TE ATACA'),(B,'dedos'):('arrugats',.7,'¿POR QUÉ','SE ARRUGAN?'),(B,'mareo'):('nausea',.7,'¿POR QUÉ','TE MAREAS?'),(B,'gallina'):('pell',.7,'PIEL DE','GALLINA'),(B,'cafe'):('mentida',.7,'EL CAFÉ','TE ENGAÑA'),(B,'mocos'):('un litre',.8,'1 LITRO','CADA DÍA'),(B,'sol'):('que',.7,'1 SEGUNDO','MIRANDO AL SOL'),(B,'flato'):('punyalada',.7,'¿QUIÉN TE','APUÑALÓ?'),(B,'cosquillas'):('que pari',.7,'¿POR QUÉ TÚ','NO PUEDES?')}
JS='''([a,b])=>{document.querySelectorAll('#sub,#gr,#fl').forEach(e=>e.style.display='none');document.querySelectorAll('#st div[style*="nowrap"]').forEach(e=>e.style.visibility='hidden');let d=document.getElementById('pt');if(!d){d=document.createElement('div');d.id='pt';document.getElementById('v').appendChild(d)}
const mida=s=>Math.min(250,1990/(s.length+.6));d.style.cssText='position:absolute;left:0;right:0;top:120px;z-index:99;text-align:center;font-family:Brico;font-weight:800;font-stretch:76%;line-height:.98;letter-spacing:-2px;transform:rotate(-3deg);filter:drop-shadow(0 12px 0 rgba(0,0,0,.28))';
d.innerHTML=`<div style="font-size:${mida(a)}px;color:#fff;-webkit-text-stroke:36px #0B0F4A;paint-order:stroke fill">${a}</div><div style="font-size:${mida(b)}px;color:#FFE04A;-webkit-text-stroke:38px #C4100C;paint-order:stroke fill;margin-top:8px">${b}</div>`}'''
def main():
    vol=sys.argv[1].split(',') if len(sys.argv)>1 else None; fets=[]
    with sync_playwright() as p:
        port=R.serve()
        for (t,k),(pla,u,a,b,*y) in PORT.items():
            if vol and k not in vol: continue
            d=R.ROOT/'videos'/t/k; br,g=R.page(p,port,d,k,1); S={s[0]:s for s in g.evaluate('info')['shots']}; s=S[pla]; g.evaluate(f'seek({s[1]+max(.45,s[2]*u) if s[2]>.6 else s[1]+s[2]*u})'); g.evaluate(JS,[a,b]); y and g.evaluate(f"document.getElementById('pt').style.top='{y[0]}px'")
            g.screenshot(path=str(d/'portada.jpg'),type='jpeg',quality=92); br.close(); fets.append(str(d/'portada.jpg')); print(k,flush=True)
    n=len(fets); i=sum([['-i',f] for f in fets],[]); c=min(n,8)
    subprocess.run(['ffmpeg','-y','-v','error',*i,'-filter_complex',''.join(f'[{j}]scale=230:-1[a{j}];' for j in range(n))+''.join(f'[a{j}]' for j in range(n))+(f"xstack=inputs={n}:layout={'|'.join(f'{(j%c)*230}_{(j//c)*409}' for j in range(n))}:fill=black" if n>1 else 'null'),'-frames:v','1','-q:v','3','/tmp/portades.jpg'],check=True)
main()
