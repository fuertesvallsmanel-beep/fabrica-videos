"""010 · «Un cocinero comió arroz de 3 días. Su hígado falló.» — llarg en caricatura (≈ 3 min). NOMÉS TEXT, versió 4 (1/01/2027): cap veu pagada.
v1 descartada (massa semblant a Organ Drama). v4: refeta després de tres revisions dures (metge, espectador, guionista).
Mode dialogue (1 crèdit / 100 caràcters): N Francisco · T Tito Antonio · J cap d'obra Brian · O el nou Roger · M cervell Chris. LA TOXINA ÉS MUDA SEMPRE: senyor educat amb maleta.
MOTOR: misteri. Cinc persones, el mateix arròs: per què ell? Pista al s 12 («otra vez arroz»); es resol a l'últim terç: al matí n'havia tastat UNA CULLERETA i va vomitar. El tema: el cos ja l'havia avisat.
ARC: el nou avisa i el cap no l'escolta → «Le avisé.» → al final, el cap li demana l'opinió.
RÈTOLS EN PANTALLA (no es diuen): lloc i hora a cada canvi (ESTÓMAGO 19:00 · HÍGADO · ESA MISMA MAÑANA 10:00) i TOTS els senyals d'alarma (també dolor fort, molta son i empitjorar).
CAS REAL: Schreiber i col., Toxins 2022, 14, 12 (PMC8779543). En Tito ocupa el lloc del cuiner; mai la cara d'una persona real. «Dos cops = pitjor» és SOSPITA dels metges. No se sap quan es va formar la toxina: no culpar la nevera."""
ESC=[
('0 · GANXO (taula del refugi, 19:00)',[
('N','Cinco personas cenan arroz de hace tres días. En media hora, vomitan las cinco.'),
('N','Cuatro mejoran. Al cocinero le falla el hígado.'),('T','¿Yo cuál soy?'),('N','El cocinero.'),
]),
('1 · LA PORTA DE L’ESTÓMAC',[
('O','Jefe, otra vez arroz.'),('J','¿Vivo o muerto?'),('O','Muerto. Y frito.'),('J','Que pase.'),
('O','¿Y este?'),('J','¿Se mueve?'),('O','No.'),('J','¿Respira?'),('O','Tampoco.'),('J','Entonces es comida.'),
('N','Error.'),
]),
('2 · L’ALARMA',[
('O','Jefe, alguien está tocando la alarma.'),('J','¿Quién?'),('O','El de la maleta.'),
('N','No es comida. Es una toxina. Y esa alarma sube por un nervio, directo al cerebro.'),
('M','Aquí cerebro. Sáquenlo.'),('O','¿El arroz?'),('M','Todo.'),
]),
('3 · L’EVACUACIÓ',[
('N','Primero, saliva, para proteger los dientes.'),('T','¿Por qué estoy babeando?'),
('J','A la de tres. Una…'),('O','¿Y el dos?'),('J','Nunca esperan.'),
('O','Listo. Salió todo.'),('J','¿Y el de la maleta?'),('O','Ese se fue por abajo.'),
]),
('4 · D’ON VE',[
('N','Pasó de verdad. Austria, dos mil veintiuno.'),
('T','Pero si el arroz estaba frito.'),
('N','El calor mata a las bacterias. Al veneno que dejaron, no.'),('T','¿Cuánto aguanta?'),
('N','Más de una hora a ciento veintiún grados.'),('J','¿Y el ácido?'),('O','Se bañó en él. Pidió una toalla.'),
]),
('5 · EL FETGE S’APAGA (pla estrella, el més gran)',[
('N','En el hospital, sus cuatro compañeras mejoran. Él, no. Y cenaron lo mismo.'),
('O','Jefe, se fue la luz en el hígado.'),('J','¿En qué piso?'),('O','En todos.'),
('N','Cada célula del hígado tiene cientos de baterías. La toxina las descarga.'),
('J','Pues se cargan a mano.'),('O','¿Cuántas son?'),('J','Tú pedalea.'),
('N','Sin hígado, la sangre casi no coagula.'),('J','Que nadie lo pinche.'),
('N','Los médicos empiezan a hablar de un trasplante.'),('O','¿Nos van a desalojar?'),('J','Pedalea.'),
('O','No siento las piernas.'),('J','Si paras, se apaga.'),
]),
('6 · LA PREGUNTA',[
('N','El mismo arroz. La misma mesa. ¿Por qué él?'),('T','¿Porque cociné yo?'),('N','No.'),
('J','Nuevo. Cuando llegó la cena, dijiste algo.'),('O','Otra vez arroz.'),('J','¿Cómo que otra vez?'),
('O','En el turno de la mañana ya entró uno.'),
]),
('7 · LA PISTA (esa misma mañana, 10:00)',[
('N','Ese mismo día, a las diez, el cocinero probó el arroz. Una cucharadita. Y vomitó.'),('N','Descansó dos horas, se sintió bien… y a las siete, cenó.'),
('J','¿Y por qué no me avisaste?'),('O','Le avisé.'),
('N','Fue el único que comió dos veces. Sus médicos creen que pudo ser la dosis. No es seguro.'),
]),
('8 · TORNA LA LLUM',[
('N','Cinco días en cuidados intensivos. Y entonces, sin trasplante…'),
('O','¡Jefe, hay luz! ¿Ya puedo parar?'),('J','Ahora sí.'),
('N','Se recuperó.'),
]),
('9 · LA REGLA',[
('T','Pero el arroz estaba en el refrigerador.'),('N','Tres días. A ocho o nueve grados.'),
('J','Nuevo. ¿Cuál es la regla?'),('O','Al frío antes de una hora. A cinco grados o menos. Y máximo, un día.'),
('N','Y si algo ya te hizo vomitar, no lo pruebes otra vez.'),('J','Apúntalo.'),
('N','Si no retienes ni el agua, ves sangre, te confundes o te pones amarillo: a urgencias.'),
('T','¿Y a cuántos grados está el mío?'),('N','Ve a mirar. ¿Y el tuyo? Escríbelo abajo.'),
]),
('10 · BUCLE (i tall sec)',[
('O','Jefe, llegó la cena.'),('J','¿Viva o muerta?'),('O','Pasta.'),('J','¿De cuándo?'),('T','Del martes.'),
('J','Nuevo. ¿Tú qué opinas?'),('O','Que es domingo.'),('J','Cierren todo.'),('O','Jefe… volvió el de la maleta.'),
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
