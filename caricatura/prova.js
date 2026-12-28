import * as K from './caric.js'; import * as X from './espai.js'; const {g,marc}=K;
export const INI=0,FI=9; const E={tee:'#2f7bff',teeo:'#1f57c9',guants:0};
export const quadre=t=>{K.reinicia();const i=Math.floor(t);const L=[
()=>X.nau(t,{coses:[['bossa',300,300,.8],['mitjo',1100,800,.8],['clau',800,200,.8]]})+g(K.tito({t,...E,mini:1,gros:1,D:[250,-60,40,'oberta',10],E:[-260,40,-40,'oberta',-10]}),760,560,12,.9),
()=>X.casa(t)+g(K.tito({t,guants:0,D:[260,40,60,'puny'],lid:.4}),900,860,0,1.1)+g(X.pizza(.5),1190,900,20,1)+g(X.caixes(6),1640,980),
()=>X.cel(t)+X.terra(t,560,760,420)+X.iss(1300,360,.9,-14,t)+X.sol(t,1760,150,70),
()=>X.cel(t)+X.coet(500,520,.8,10,t,{dins:X.cara({t,...E,b:{t:'dents',o:.5,w:50}},.42)})+X.capsula(1350,800,.85,0,t,{para:1,dins:X.cara({t,...E},.32)}),
()=>K.estomac(t,{pal:K.PAL.nucli})+X.cromo(1300,520,1,1.2,8)+g(K.tito({t,casc:1,tee:'#ff9d1c',teeo:'#d67300'}),560,880,0,1.1),
()=>K.estomac(t,{pal:K.PAL.os})+X.os(1200,560,700,220,-8)+g(K.tito({t,casc:1,mini:1,tee:'#ff9d1c',teeo:'#d67300',ocell:1}),480,560,0,.9)+X.ullTall(t,1200,900,150,{infl:1}),
()=>X.estepa(t)+X.silueta(t,500,480,.8,0,.45)+g(K.tito({t,...E,mini:1,globus:1}),1100,560,0,.9)+X.dia(340),
()=>X.lab(t)+X.diari('¡YA NO SON','GEMELOS!',500,540,.9,-5)+X.portafolis('',1350,560,.9,4)+X.segell('FALSO',900,700,150,'#d8324f',-12,1),
()=>X.tunel(t,960,500,2,['#e0364f','#c42841'],'#5a0a1e','#8a1430')+X.globul(500,400,110,20)+X.punxa(1300,600,150,t)+X.crono(300,800,.9,1)+X.adn(t,600,1600,200,90)+g(X.maleta(),900,860)
];return marc(L[i]());};
