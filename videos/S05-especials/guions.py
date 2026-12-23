# Especials. «Superpoderes» (estrena de cinema del 18/12/2026, sense cap personatge ni marca de la pel·lícula)
L={'doomsday':[
"Llega el fin del mundo… y te dan un superpoder. ¿Cuál eliges? Cuidado: tu cuerpo no viene preparado.",
"¿Supervelocidad? De cero a mil kilómetros por hora, en un segundo. Tu cráneo arranca… y tu cerebro choca contra él. Fin.",
"¿Elástico? Estiras el brazo tres metros. Pero un nervio, con solo un quince por ciento más de largo, ya se queda sin sangre. Adiós, mano.",
"¿Gigante? Diez veces más alto, pesas mil veces más. Pero tus huesos solo son cien veces más gruesos. Primer paso… crac.",
"¿Invisible? La luz te atraviesa entero. También los ojos. Nadie te ve… y tú tampoco ves nada.",
"¿Y el mejor poder? Ya lo tienes. Te cortas, y te reparas solo. Y cada segundo fabricas unos dos millones de glóbulos rojos nuevos.",
"Así que, cuando llegue el fin del mundo… elige bien. ¿Tú, cuál te quedas?"],
'dosadn':["Una prueba de ADN dijo que no era la madre de sus hijos. Pero los había parido ella.",
"Estados Unidos, dos mil dos. Un juez manda a un testigo al siguiente parto. Nace el bebé, le sacan sangre en el momento… y el ADN repite: ella no es la madre.",
"¿Cómo puede ser? Imagina dos universos. En uno, naces tú. En el otro… nace tu gemelo.",
"Pues dentro de su mamá empezaron dos bebés. Dos hermanas. Y muy, muy pronto, se fusionaron… en una sola persona.",
"Por eso su cuerpo tenía dos ADN. Su sangre era de una. Y sus óvulos… de la otra.",
"O sea: para el ADN, la madre de sus hijos era la hermana que nunca nació.",
"Se llama quimerismo. Y casi nadie que lo tiene lo sabe, porque casi nadie lo busca.",
"Así que mírate bien al espejo. A lo mejor… ahí dentro sois dos."],
'multiverso':["Se abre un portal. Al otro lado… estás tú. Otro tú. ¿Cruzas? Depende del universo que te toque.",
"Universo espejo. Todo está al revés: hasta las moléculas. El azúcar sabe dulce, te llenas… pero tu cuerpo casi no puede usarlo. Comes, y comes… y te mueres de hambre.",
"Universo pesado. La gravedad es cinco veces más fuerte. Tu sangre pesa tanto, que no llega al cerebro. En segundos… se te apaga la luz.",
"Universo gemelo. Idéntico al tuyo. Pero hecho de antimateria. Tu otro tú sonríe, y te da la mano.",
"Mala idea. Si se tocan, los dos se vuelven energía. Como sesenta veces la bomba más potente de la historia.",
"¿Existe el multiverso? Nadie lo ha probado. Pero piensa esto: tus padres podían tener unos setenta billones de hijos distintos. Y saliste tú.",
"En casi todos los demás universos… no estás. Entonces… ¿cruzas?"]}
CFG={'doomsday':dict(musica='marca/musica_shorts_epica.mp3'),'dosadn':dict(musica='marca/musica_shorts_misteri.mp3'),'multiverso':dict(musica='marca/musica_espai.mp3')}
VEU=lambda k:L[k]
FONTS={'velocitat':'0→277,8 m/s en 1 s = 28 g; cop del cervell contra el crani: mecanisme de la commoció','nervi':'Lundborg i Rydevik 1973: isquèmia completa del nervi a ~15 % d\'estirament','gegant':'Haldane 1926, On Being the Right Size','invisible':'U. Texas (Coker): retina transparent = cec','adn':'Lydia Fairchild, Washington 2002: embryo.asu.edu/pages/case-lydia-fairchild-and-her-chimerism-2002; NEJM 2002;346:1545 (Yu) cas semblant. No dir-ne el nom al vídeo','mirall':'L-glucosa: dolça i gairebé no metabolitzada (Levin 1995, FASEB J)','5g':'pilots sense vestit: pèrdua de consciència a ~5 g en 5-10 s','antimateria':'E=mc²: 140 kg = 1,26e19 J ≈ 3.000 Mt = 60 bombes Tsar (50 Mt)','fills':'2^23 × 2^23 ≈ 7e13, sense comptar recombinació','globuls':'~2-2,4 milions/s'}
if __name__=='__main__': print(sum(map(len,L['doomsday'])))
