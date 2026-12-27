// MANS de l'estil «tinta» (27/12/2026, queixa del Manel: «les mans estan mal fetes»). Cada dit és una peça amb contorn propi; el polze sempre va a part; ungles a l'índex i al polze.
// Totes tornen un grup SVG. o = personatge (a pell, b ombra, tee màniga, llarga: jersei). Els dits apunten a −x a les mans canòniques (apunta, puny) i es giren amb transform.
const UNG='#FFE9DC';
const U_=(ps,o,e=20,c)=>ps.map(([d,w])=>L(d,w+e)).join('')+ps.map(([d,w])=>L(d,w,c||o.a)).join('');
const dt=(d,w,o,c)=>L(d,w+17)+L(d,w,c||o.a);
const ungla=(x,y,r,k=1)=>G(`translate(${x},${y}) rotate(${r}) scale(${k})`,F('M-15 -9 C-20 -4 -20 6 -15 10 L8 10 C14 6 14 -6 8 -10Z',UNG,4.5));
const plec=d=>L(d,6);
// màniga: long → jersei fins al canell; curta → comença més avall (sovint fora de quadre)
const LR=(d,w,c=INK)=>`<path d="${d}" fill="none" stroke="${ESS&&c===INK?LNK:c}" stroke-width="${ESS&&c===INK?w-12:w}" stroke-linejoin="round"/>`;
const manega=(d,w,o,cuff)=>(ESS?LR(d,w+9,fosc(o.tee[0])):LR(d,w+22))+LR(d,w,o.tee[0])+cuff;
/* 1 · pinça al nas: índex per damunt, polze per sota (origen = punta del nas) */
const manPinca=(o=GENT.tito)=>{const br='M196 190 C214 330 262 560 340 900';
 return`<g filter="url(#sil)">${U_([[br,112],['M166 108 L182 156',146],['M72 -34 Q124 -26 158 46',62],['M6 -4 Q34 -34 74 -34',46]],o)}`
 +`${L('M250 250 C262 420 306 620 372 880',28,o.b)}${L('M232 88 C250 130 246 176 236 204',22,o.b)}`
 +`${F('M22 20 Q48 -8 82 -8 Q112 6 120 44 L118 84 L60 80Z',o.b,7)}${L('M40 34 Q66 18 100 40',7)}`
 +`${L('M4 34 Q18 80 62 104 Q104 126 146 152',74)}${L('M4 34 Q14 74 56 100',46,o.a)}${L('M56 100 Q104 126 150 156',58,o.a)}${L('M140 120 L196 196',74,o.a)}${L('M66 126 Q104 146 134 176',12,o.b)}`
 +`${ungla(0,-10,-36,.95)}${ungla(6,42,62,.95)}${plec('M66 -54 q10 -5 20 -1')}${plec('M40 98 q-3 10 -10 14')}${plec('M176 62 q12 10 16 26')}`
 +(o.llarga?manega('M214 330 C238 480 280 680 340 900 L420 1140',138,o,L('M272 372 C292 520 336 700 392 900',34,o.tee[1])+L('M136 346 L286 318',40)+L('M136 346 L286 318',22,o.tee[1])):manega('M318 800 L430 1130',190,o,L('M372 800 L480 1110',52,o.tee[1])))+'</g>'};
/* 2 · índex estirat (canònica: apunta a −x, punta a l'origen). br: camí de l'avantbraç · sl: màniga [camí, amplada] */
const manApunta=(o=GENT.tito,br='M250 58 C360 66 470 130 650 330',sl)=>{
 return U_([[br,108],['M196 40 L214 80',118]],o)+[['M164 140 L206 136',38],['M154 100 L206 98',44],['M150 56 L206 54',46]].map(([d,w])=>dt(d,w,o)).join('')
 +L('M4 0 L140 2',66)+L('M4 0 L140 2',49,o.a)+L('M140 4 L196 20',54,o.a)+L('M196 40 L222 78',112,o.a)+L('M150 156 Q200 158 246 128',20,o.b)
 +L('M176 78 Q214 74 250 16',64)+L('M176 78 Q214 74 250 16',46,o.a)+L('M240 30 L266 42',62,o.a)
 +ungla(2,-6,0,1.0)+ungla(172,77,-2,.95)+plec('M78 -10 q4 9 0 19')+plec('M88 -8 q3 8 0 15')+(sl||'')};
/* 3 · puny (canònic: nusos a −x, canell a (170,10)) */
const manPuny=(o=GENT.tito)=>U_([['M104 -8 L112 34',132]],o)+[['M14 82 L84 78',38],['M2 42 L90 42',44],['M-4 -4 L90 -2',46],['M4 -50 L90 -44',45]].map(([d,w])=>dt(d,w,o)).join('')+L('M98 -6 L112 40',118,o.a)+L('M40 100 Q92 108 140 88',18,o.b)
 +L('M44 26 Q92 34 138 58',58)+L('M44 26 Q92 34 138 58',41,o.a)+L('M122 40 L166 60',52,o.a)+ungla(42,22,8,.92)+plec('M52 -28 h32')+plec('M96 12 q4 -8 2 -16');
/* 4 · mà que aguanta l'hamburguesa: palmell al darrere, polze al davant */
const manAgafa=(o,cosa,colz)=>`<g filter="url(#sil)">${[['M34 -112 Q96 -108 132 -40',44],['M70 -96 Q120 -84 146 -20',44]].map(([d,w])=>dt(d,w,o)).join('')}${U_([[colz?'M170 70 C196 190 196 300 168 400 L-30 640':'M170 70 C206 220 262 480 340 800',112],['M136 -10 L158 50',118]],o)}${colz?L('M214 190 C226 280 218 350 190 410',24,o.b)+L('M74 510 L-40 680',150,fosc(o.tee[0]))+L('M74 510 L-40 680',140,o.tee[0]):L('M222 180 C242 320 290 520 350 760',26,o.b)}</g>${cosa}${L('M26 10 Q86 -6 146 40',74)}${L('M26 10 Q86 -6 146 40',52,o.a)}${L('M146 40 L172 80',54,o.a)}${ungla(24,7,-8,1.1)}${plec('M84 -18 q5 9 2 18')}`
 +(o.llarga?`<g filter="url(#sil)">${manega('M206 236 C238 400 288 600 350 800 L430 1050',136,o,L('M262 270 C290 420 340 610 396 790',34,o.tee[1])+L('M128 262 L276 220',40)+L('M128 262 L276 220',22,o.tee[1]))}</g>`:'');
