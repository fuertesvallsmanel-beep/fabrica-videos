"""010 · «Comió arroz de hace 3 días y casi pierde el hígado» — llarg en caricatura (≈ 4 min). NOMÉS TEXT, versió 2 (1/01/2027): cap veu pagada.
La v1 (espora + festa + «regal») era massa semblant a Organ Drama, «Your Organs When You Throw Up» (arròs oblidat, microones, els bacteris deixen un regal): DESCARTADA. No hi tornis.
Mode dialogue (1 crèdit / 100 caràcters): N Francisco · T Tito Antonio · J cap d'obra Brian · O el nou Roger · M control Chris · X la toxina Chris (muda fins a l'última frase).
MOTOR: misteri mèdic. Cinc persones, el mateix arròs: per què ell? La pista és a la vista des del s 12 («otra vez arroz») i es resol a l'últim quart (n'havia menjat dos cops).
Broma que aguanta: «¿Vivo o muerto? — Muerto. — Que pase.» El dolent és callat i educat, amb maleta.
CAS REAL: Schreiber i col., Toxins 2022, 14, 12 (PMC8779543). En Tito ocupa el lloc del cuiner: mai la cara d'una persona real; to respectuós (es va curar)."""
ESC=[
('0 · GANXO (taula del refugi, 19:00)',[
('N','Cinco personas cenan el mismo arroz. Media hora después, las cinco están vomitando.'),
('N','Cuatro se recuperan. Al quinto se le apaga el hígado.'),('T','¿Yo cuál soy?'),('N','El quinto.'),
]),
('1 · LA PORTA DE L’ESTÓMAC',[
('O','Jefe, otra vez arroz.'),('J','¿Vivo o muerto?'),('O','Muerto. Y frito.'),('J','Que pase.'),
('O','¿Y este?'),('J','¿Se mueve?'),('O','No.'),('J','¿Respira?'),('O','Tampoco.'),('J','Entonces es comida.'),
('N','No es comida. Y nadie lo va a ver venir.'),
]),
('2 · 30 MINUTS',[
('N','Pasó de verdad. Verano de dos mil veintiuno, un refugio en los Alpes de Austria. Él era el cocinero.'),
('O','Jefe, están tocando el timbre.'),('J','¿Quién?'),('O','El que es comida.'),
('N','Es una toxina. Toca un nervio que sube de la barriga al cerebro. Y el cerebro no hace preguntas.'),
('M','Aquí control. Sáquenlo.'),('O','¿El arroz?'),('M','Todo.'),
]),
('3 · L’EVACUACIÓ (pla estrella)',[
('N','Vomitar es una maniobra. Primero, mucha saliva, para proteger los dientes.'),('T','¿Por qué estoy babeando?'),
('N','Después, el intestino empuja al revés.'),('O','Jefe, vamos en sentido contrario.'),('J','Ya lo sé.'),
('N','Y se cierra la puerta de los pulmones.'),('J','A la de tres. Una…'),('O','¿Y el dos?'),('J','Nunca esperan.'),
('O','Listo. Salió todo.'),('J','¿Todo?'),('O','Casi.'),
]),
('4 · D’ON VE',[
('T','Pero si lo freí.'),
('N','Y mataste a las bacterias. Habían venido en el arroz, desde la tierra, dentro de una coraza que aguanta el hervor.'),
('N','Pero antes, en algún momento de esos tres días, despertaron, se multiplicaron y fabricaron esto. Y esto aguanta más de una hora a ciento veintiún grados.'),
('J','Échenle ácido.'),('O','Ya le echamos. Pidió una toalla.'),
]),
('5 · EL FETGE S’APAGA (pla estrella)',[
('N','En el hospital, sus cuatro compañeras mejoran. Él, no.'),
('O','Jefe, se fue la luz en el hígado.'),('J','¿En qué parte del hígado?'),('O','En el hígado.'),
('N','Cada célula tiene cientos o miles de baterías. La toxina se mete en ellas y las descarga.'),
('N','Y el hígado fabrica las piezas que frenan una hemorragia. Una de ellas cayó al ocho por ciento.'),
('M','¿Y eso qué significa?'),('J','Que nadie lo pinche.'),
('N','Los médicos empiezan a hablar de un trasplante.'),('O','¿Nos cambian el hígado?'),('J','Aquí no se cambia nada. ¡Enciendan algo!'),
]),
('6 · LA PREGUNTA',[
('N','El mismo arroz. La misma mesa. Los cinco, jóvenes y sanos. ¿Por qué él?'),
('J','Nuevo. Cuando llegó la cena, ¿qué dijiste?'),('O','Otra vez arroz.'),('J','¿Cómo que otra vez?'),
]),
('7 · LA PISTA (10:00 del mateix dia)',[
('N','Diez de la mañana. El cocinero prueba el arroz.'),('N','Vomita. Una sola vez. Descansa un rato, y sigue.'),('T','Algo me habrá caído mal.'),
('N','Nueve horas después, cena lo mismo.'),
('O','Jefe… el de esta mañana nunca se fue.'),
('N','Fue el único que comió dos veces. Y, según sus médicos, todo apunta a que, cuanta más toxina, peor.'),
]),
('8 · TORNA LA LLUM',[
('N','Pasa cinco días en cuidados intensivos. Y, sin trasplante, el hígado vuelve a encenderse.'),('O','¡Jefe, hay luz!'),('J','Que nadie toque nada.'),
('N','Tres días más, y a casa.'),
]),
('9 · I EL TEU?',[
('T','Pero yo guardé el arroz en el refrigerador.'),
('N','Tres días. A ocho o nueve grados.'),('O','¿Y eso es mucho?'),('N','Tendría que estar a cinco, o menos.'),
('N','En Gales midieron doscientos refrigeradores de casa. Siete de cada diez estaban demasiado calientes.'),('J','Nuevo, ve a mirar el nuestro.'),
('J','Regla nueva.'),('O','Al frío antes de una hora. Y máximo, un día.'),('N','Y si algo ya te hizo vomitar… no le des una segunda oportunidad.'),
('N','Casi siempre se pasa en un día. Pero si no retienes ni el agua, ves sangre, estás confundido o te pones amarillo, a urgencias.'),
]),
('10 · BUCLE',[
('O','Jefe, llegó la cena.'),('J','¿Viva o muerta?'),('O','Pasta.'),('J','¿De cuándo?'),('T','Del martes.'),('J','¿Y hoy qué es?'),('T','Domingo.'),('J','Cierren todo.'),('X','Buenas noches.'),
('N','¿A cuántos grados está tu refrigerador? Ve a mirar y escríbelo abajo.'),
]),
]
DIA=[(q,t) for _,L in ESC for q,t in L]
if __name__=='__main__':
    import collections; n=sum(len(t) for _,t in DIA); s=0
    for t,L in ESC:
        print(f'{s:5.0f} s  {t}'); s+=sum(len(x)/14.5+.24 for _,x in L)
    r=m=0
    for q,_ in DIA: r=r+1 if q=='N' else 0; m=max(m,r)
    print(len(DIA),'frases',n,'caràcters ≈',-(-n//100),'crèdits · ≈',round(s),'s · màxim seguit del narrador:',m,collections.Counter(q for q,_ in DIA))
