"""DESCARTAT com a llarg (Manel, 29/12/2026). 008 · «Te tragaste un chicle: ¿siete años ahí dentro?» — Dentro de Tito, episodi 2. NOMÉS TEXT, Porta A passada (29/12/2026): cap veu pagada.
Veus en mode dialogue (1 crèdit / 100 caràcters): N Francisco · T Tito Antonio · J cap d'obra Brian · O el nou Roger · X el xiclet Chris.
Premissa: el xiclet s'ha cregut el mite i arriba amb maleta i un contracte de set anys; el cap ha de treure'l abans que tanqui l'estómac. Tot el que prova falla per una raó real."""
DIA=[
# 0 ganxo (0:00–0:14)
('N','Tito acaba de tragarse un chicle.'),('T','Ups.'),('N','Y todos le dijeron lo mismo: se va a quedar ahí adentro siete años.'),
('N','Y alguien se lo tomó en serio.'),('X','Buenas. Tengo una reserva. Siete años.'),
# 1 arriba (0:14–0:50)
('J','¿Quién dejó entrar esto?'),('O','Vino con maleta, jefe.'),
('N','En el estómago de Tito hay una sola regla: todo lo que entra, sale hecho puré.'),
('J','Al ácido.'),('N','El ácido del estómago ablanda la carne y mata muchísimas bacterias. Con el chicle, empieza bien: se lleva el azúcar, el color y el sabor.'),
('X','Oiga. Yo era de fresa.'),('N','Pero debajo queda la goma. Y la goma es casi un plástico.'),('O','Jefe, está más limpio que antes.'),('X','¿Hay sauna?'),
# 2 enzims (0:50–1:20)
('J','Traigan las tijeras.'),('N','Las enzimas: cada una corta una sola cosa.'),
('O','¿Y cuál corta goma?'),('J','A ver… Ninguna.'),('N','Ninguna. Tu cuerpo nunca necesitó digerir un neumático.'),

# 3 enganxat? (1:20–1:50)
('N','Y si no se corta… ¿se pega?'),('J','¡Agárrenlo antes de que se pegue!'),
('N','Pero aquí adentro no hay nada seco. Las paredes están cubiertas de moco, y se renuevan cada pocos días.'),
('X','No me puedo ni sentar.'),('N','Un chicle se pega a tu zapato. A tu estómago, no.'),('J','Bien. Si no se pega, se va. ¡A la puerta!'),
# 4 el pílor (1:50–2:30)
('N','La puerta de salida se llama píloro. Y es muy estricta: mientras comes, deja pasar trocitos de uno o dos milímetros.'),
('O','¿Cuánto mide usted?'),('X','Dos centímetros. Pero me encojo.'),('J','No cabe.'),
('N','Ni ácido, ni tijeras, ni puerta.'),('O','Entonces… ¿siete años?'),('X','Voy a deshacer la maleta.'),
# 5 el servei de neteja (2:30–3:20)
('J','Queda una cosa. La limpieza.'),
('N','Cuando llevas horas sin comer, tu estómago hace algo que casi nadie sabe: se barre solo. Una ola de músculo lo recorre de punta a punta, y la puerta se abre mucho más.'),
('N','Pasa cada hora y media o dos horas. A veces hasta se oye. ¿Ese rugido de tripas? No siempre es hambre. A veces es la escoba.'),
('O','¿Y cuándo pasa?'),('J','En cuanto deje de comer.'),('T','Una galletita.'),('J','¡No!'),
('N','Un solo bocado, y la limpieza se cancela.'),('J','Otra vez. Desde cero.'),('T','Y otra.'),('J','¡Tito!'),('X','Me cae bien ese muchacho.'),
# 6 el cas real (3:20–3:55)
('O','Jefe, ¿alguna vez alguno se quedó de verdad?'),('J','Uno no. Muchos.'),
('N','Es raro, pero pasó. En mil novecientos noventa y ocho, unos médicos contaron el caso de tres niños. Dos los tragaban a diario, y se les hizo un tapón en el intestino. Tuvieron que sacárselo.'),
('N','El problema nunca fue un chicle. Fue la colección.'),('O','¿Viene solo?'),('X','Vengo solo. Lo juro.'),
# 7 l'onada (3:55–4:30)
('N','Once de la noche. Tito por fin se duerme.'),('O','Jefe… ¿oye eso?'),('J','Es la escoba. ¡Todos a la pared!'),('X','¿Qué es eso?'),('J','Su salida.'),
('X','¡Pero yo pagué siete años!'),('N','Y la puerta, por una vez, se abre.'),
# 8 budells (4:30–5:00)
('N','Luego, metros y metros de intestino. Un día. Quizá dos.'),
('X','Bonito lugar. Huele raro.'),('N','Y sale. Casi con la misma forma con la que entró.'),
# 9 final (5:00–5:30)
('O','¿Cuánto estuvo, jefe?'),('J','Dos días y medio.'),('N','No fueron siete años. Lo normal son unos pocos días. Si un niño traga muchos, le duele la panza o no va al baño, al médico.'),
('J','Bueno. Se acabó. Todos a dormir.'),('T','¿Quieres un chicle?'),('J','No. No, no, no.'),('X','Buenas. Vengo de parte de mi primo.'),
('N','¿Qué se traga Tito la próxima? Dímelo abajo.'),
]
FONTS=['Milov et al. (1998). Chewing gum bezoars of the gastrointestinal tract. Pediatrics 102:e22 — pubmed.ncbi.nlm.nih.gov/9685468','Scientific American, «Chewing Gum Takes Seven Years to Digest» (goma indigerible; el que es veu a les colonoscòpies no sol tenir més d\'una setmana)','Colorado State University, Gastric motility (pílor 1–2 mm; complex motor migratori entre àpats) — vivo.colostate.edu/hbooks/pathphys/digestion/stomach/motility.html','PMC6850045 (els sòlids indigeribles grans esperen i surten de cop després de la digestió)']
if __name__=='__main__':
    n=sum(len(t) for _,t in DIA); print(len(DIA),'frases',n,'caràcters ≈',-(-n//100),'crèdits'); import collections; print(collections.Counter(q for q,_ in DIA)); print('≈',round(n/14.5+len(DIA)*.22),'s')
