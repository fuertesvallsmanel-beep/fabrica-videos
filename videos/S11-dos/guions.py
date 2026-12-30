# 30/12/2026 · Segon Short del dia (15:00 UTC). Triats pel Manel: agulla, vaixell, ronyons. Estil de sempre (Motor 2.3).
S = {
"aguja": ["Ves la aguja… y despiertas en el suelo. Y casi no perdiste sangre. ¿Qué te apagó?",
"Primero, tu cuerpo pisa el acelerador: el corazón corre, y la presión sube.",
"Y de golpe, pisa el freno. A fondo. El pulso cae, y la presión se desploma.",
"Tu cerebro es el último piso del edificio. Sin presión, la sangre no llega arriba… y se apaga la luz.",
"Lo raro es que con una araña pasa lo contrario: tu corazón se dispara, y sigues de pie.",
"¿Para qué serviría caerse? Una teoría: con menos presión, una herida sangra menos. Nadie lo ha demostrado.",
"¿Te pasa? Avisa, acuéstate, y aprieta brazos y piernas unos diez segundos. Puede ayudar a subir la presión.",
"No es cobardía: es un reflejo. Mándaselo a ese amigo tan valiente… que mira a la pared cuando lo pinchan."],
"burbuja": ["El barco se hundió, y el cocinero seguía adentro. A treinta metros, a oscuras. ¿Cuánto podrá respirar?",
"Encontró una burbuja de aire atrapada, del tamaño de un baño. ¿Alcanza eso?",
"Lo que más miedo da no es quedarse sin oxígeno. Es tu propio aliento.",
"Cada vez que sueltas aire, llenas el cuarto de dióxido de carbono. Con un cinco por ciento, te confundes. Con un poco más, te desmayas.",
"Pero tuvo suerte. A esa profundidad, el aire está apretado: cabe cuatro veces más. Y el agua fría se fue tragando parte del veneno.",
"Pasaron sesenta horas. Por fin llegaron unos buzos… a recoger cuerpos. Y de la oscuridad, salió una mano.",
"Ni así podía subir: su sangre estaba cargada de gas. Pasó días en una cámara, volviendo poco a poco a la presión normal.",
"Juró que nunca más se acercaría al mar. Dos años después… era buzo profesional."],
"rinones": ["Te trasplantan un riñón… y ahora tienes tres. ¿Se equivocó el cirujano?",
"No. Los viejos, casi siempre, se quedan ahí. Solo los sacan si dan problemas.",
"Están en el fondo de tu espalda, y quitarlos es otra operación. Así que se quedan, como muebles viejos en el sótano.",
"¿Y el nuevo? Ni siquiera va con ellos. Te lo ponen delante, abajo, en la barriga.",
"No es un capricho: ahí es más fácil conectarlo. Como una lavadora nueva: entrada, salida… y el desagüe, directo a la vejiga.",
"A veces arranca enseguida. A veces tarda semanas en despertar.",
"¿Y si con los años necesitas otro? Tampoco sacan los anteriores. Un cirujano cuenta que tiene pacientes con cinco.",
"Así que si alguien te dice que tiene tres riñones, no está presumiendo. Uno se lo regaló otra persona."],
}
VEU = lambda k: S[k]
CFG = {k: {"musica": "marca/musica_shorts_epica.mp3", "mus_ini": 25} for k in S}
