# Especials. «Superpoderes» (estrena de cinema del 18/12/2026, sense cap personatge ni marca de la pel·lícula)
L={'doomsday':[
"Llega el fin del mundo… y te dan un superpoder. ¿Cuál eliges? Cuidado: tu cuerpo no viene preparado.",
"¿Supervelocidad? De cero a mil kilómetros por hora, en un segundo. Tu cráneo arranca… y tu cerebro choca contra él. Fin.",
"¿Elástico? Estiras el brazo tres metros. Pero un nervio, con solo un quince por ciento más de largo, ya se queda sin sangre. Adiós, mano.",
"¿Gigante? Diez veces más alto, pesas mil veces más. Pero tus huesos solo son cien veces más gruesos. Primer paso… crac.",
"¿Invisible? La luz te atraviesa entero. También los ojos. Nadie te ve… y tú tampoco ves nada.",
"¿Y el mejor poder? Ya lo tienes. Te cortas, y te reparas solo. Y cada segundo fabricas unos dos millones de glóbulos rojos nuevos.",
"Así que, cuando llegue el fin del mundo… elige bien. ¿Tú, cuál te quedas?"]}
CFG={'doomsday':dict(musica='marca/musica_shorts_epica.mp3')}
VEU=lambda k:L[k]
FONTS={'velocitat':'0→277,8 m/s en 1 s = 28 g; cop del cervell contra el crani: mecanisme de la commoció','nervi':'Lundborg i Rydevik 1973: isquèmia completa del nervi a ~15 % d\'estirament','gegant':'Haldane 1926, On Being the Right Size','invisible':'U. Texas (Coker): retina transparent = cec','globuls':'~2-2,4 milions/s'}
if __name__=='__main__': print(sum(map(len,L['doomsday'])))
