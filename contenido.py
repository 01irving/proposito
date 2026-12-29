"""Todo el texto que la app toma de «Life on Purpose», de Victor J. Strecher.

Son traducciones libres y breves al español, hechas a partir del libro
(HarperOne, 2016) y de las diapositivas «Basic steps to becoming PURPOSEFUL»
del curso del autor. No sustituyen la lectura del libro.
"""

TITULO = "Mi Propósito"
SUBTITULO = "Cuaderno interactivo basado en «Life on Purpose», de Victor J. Strecher"

# ---------------------------------------------------------------------------
# Paso 1 · Valores centrales (cap. 3, «Finding Your Purpose», paso 1)
# ---------------------------------------------------------------------------
VALORES = [
    "Logro",
    "Comunidad",
    "Creatividad",
    "Disfrute",
    "Pericia",
    "Independencia",
    "Amabilidad",
    "Relaciones",
    "Reputación",
    "Responsabilidad",
    "Seguridad",
    "Autocontrol",
    "Espiritualidad",
    "Tradición",
    "Vitalidad",
]

# Aclaraciones breves propias de la app para ayudar a elegir (no son del libro).
AYUDA_VALORES = {
    "Logro": "Conseguir metas y ver resultados.",
    "Comunidad": "Pertenecer a un grupo y aportarle.",
    "Creatividad": "Inventar, expresar, hacer cosas nuevas.",
    "Disfrute": "Placer, diversión, buen vivir.",
    "Pericia": "Dominar un oficio o un tema.",
    "Independencia": "Elegir por uno mismo.",
    "Amabilidad": "Ayudar y cuidar a otras personas.",
    "Relaciones": "Vínculos cercanos: familia, pareja, amigos.",
    "Reputación": "El respeto y la imagen que otras personas tienen de ti.",
    "Responsabilidad": "Hacerte cargo de lo que importa.",
    "Seguridad": "Estabilidad y protección.",
    "Autocontrol": "Dominar los impulsos; disciplina.",
    "Espiritualidad": "Un sentido que va más allá de uno mismo.",
    "Tradición": "Honrar costumbres, familia y cultura.",
    "Vitalidad": "Salud y energía.",
}

# ---------------------------------------------------------------------------
# Los pasos
# ---------------------------------------------------------------------------
ROLES = {
    "personal": "Personal",
    "familia": "Familia",
    "trabajo": "Trabajo o escuela",
    "comunidad": "Comunidad",
}

PASOS = [
    {
        "numero": 1,
        "titulo": "Lo que más me importa",
        "corto": "1 · Valores",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 1",
        "idea": (
            "«Piensa en lo que más te importa. Esta es una lista de valores centrales. "
            "Elige los tres que más te importan en tu vida. Si tienes un valor que no "
            "está en la lista, adelante: usa ese.»"
        ),
        "nota": (
            "Cuando hayas elegido tus tres valores, tómate un tiempo para pensar o, mejor "
            "aún, escribir por qué cada uno es importante para ti. Escribirlo activa la "
            "parte del cerebro relacionada con el «yo» y abre la mente al cambio."
        ),
    },
    {
        "numero": 2,
        "titulo": "Personas a emular",
        "corto": "2 · Emular",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 2",
        "idea": (
            "«Piensa en una persona, o en varias, que te gustaría emular (no imitar). "
            "¿Alguien de tu familia? ¿Una figura histórica? ¿Un personaje público? "
            "¿Un personaje de caricatura? Es tu propósito y puedes elegir la mezcla "
            "que quieras.»"
        ),
        "nota": (
            "Emular es tomar los principios de la vida de esa persona para mejorarte, "
            "no copiar su estilo. Eres quien decides ser, así que cuidado con quién decides ser."
        ),
    },
    {
        "numero": 3,
        "titulo": "La prueba de la lápida",
        "corto": "3 · Lápida",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 3",
        "idea": (
            "«Haz la prueba de la lápida. Así es: dibuja una lápida, escribe tu nombre y "
            "escribe tu fecha de nacimiento. Como fecha de fallecimiento escribe “HOY”. "
            "¿Cuál sería tu epitafio? ¿Qué te gustaría que la gente dijera de ti en tu "
            "servicio memorial?»"
        ),
        "nota": "La prueba no busca asustar, sino despertar urgencia y propósito.",
    },
    {
        "numero": 4,
        "titulo": "Metas que más importan",
        "corto": "4 · Metas",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 4",
        "idea": (
            "«Ahora que ya conectaste con tu daimon interior, pregúntate: “¿Cuáles son "
            "las metas de mi vida que más importan?” Para facilitarlo, divídelas en metas "
            "personales, familiares, de trabajo (o escuela) y de comunidad, que tengan un "
            "valor profundo.»"
        ),
        "nota": "Fíjate que los propósitos de otras personas empiezan con «Para…» o «Ser…».",
    },
    {
        "numero": 5,
        "titulo": "Mi propósito de vida",
        "corto": "5 · Propósito",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 5",
        "idea": (
            "«Arma estas metas valiosas en un propósito de vida general. Aquí es donde "
            "quiero que te detengas y te preguntes: “¿Este propósito es más grande que "
            "yo?”. Y hazte esta pregunta simple y de siempre: “Al vivir hacia este "
            "propósito, ¿trataré a los demás como me gusta que me traten?”. Asegúrate de "
            "que el traje quede bien.»"
        ),
        "nota": (
            "Puedes tener más de un propósito, y los propósitos cambian con el tiempo. "
            "Aquí se guarda cada versión con su fecha."
        ),
    },
    {
        "numero": 6,
        "titulo": "Vestir el traje",
        "corto": "6 · Vestirlo",
        "fuente": "Cap. 3 · «Finding Your Purpose», paso 6",
        "idea": (
            "«Vístete con el traje. Publica tu propósito en un lugar que veas todos los "
            "días. Asegúrate de poder recitarlo, para ti o para otros. Considera "
            "compartirlo con las personas cercanas. Si el propósito no queda bien, "
            "cámbialo hasta que quede.»"
        ),
        "nota": "«Ahora posees la declaración más importante de tu vida.»",
    },
    {
        "numero": 7,
        "titulo": "Metas de ser, de hacer y de acción",
        "corto": "7 · Acciones",
        "fuente": "Diapositivas del curso · «Basic steps to becoming PURPOSEFUL»",
        "idea": (
            "Vivir con propósito es conectar cada día a tu mejor yo con tu propósito. "
            "Para eso, el curso del autor usa tres anillos: metas de ser (quién quieres "
            "ser), metas de hacer (cómo actúa esa persona) y metas de acción (lo que "
            "haces de forma concreta)."
        ),
        "nota": "Las metas de acción que escribas aquí aparecen como casillas en «Hoy».",
    },
]

# ---------------------------------------------------------------------------
# Ejemplos de propósitos (cap. 3 y diapositivas del curso)
# ---------------------------------------------------------------------------
PROPOSITO_STRECHER = (
    "Mi propósito es ayudar a otros a crear un propósito en sus vidas, enseñar a cada "
    "estudiante como si fuera mi propia hija, ser un esposo y padre comprometido, y "
    "disfrutar del amor y la belleza."
)

EJEMPLOS_PROPOSITOS = [
    ("Victor J. Strecher (el autor)", PROPOSITO_STRECHER),
    ("Dexter Gordon, saxofonista", "Ser el saxofonista tenor."),
    ("Steve Jobs", "Poner una marca en el universo."),
    ("Studs Terkel, escritor", "Hacer una mella."),
    (
        "Harry Blackmun, juez de la Corte Suprema",
        "Aliviar el sufrimiento y ejercer la compasión. Todos estamos en esto juntos: "
        "la vida es una empresa común, no individual.",
    ),
    (
        "Madeleine L'Engle, escritora",
        "Vivir plenamente, experimentando cada momento, consciente, alerta y atenta. "
        "Estamos aquí, cada uno de nosotros, para escribir nuestra propia historia.",
    ),
    (
        "Ronald Graham, matemático",
        "Seguir intentando entender un poco más a fondo el universo en el que estamos "
        "todos, y dar un paso más en esa búsqueda sin fin. Y divertirme en el camino.",
    ),
    (
        "Gary Lamb, agricultor",
        "Devolver algo significativo a toda la sociedad, aliviar el hambre en el mundo, "
        "hacer del mundo un lugar mejor para los que aún no han nacido.",
    ),
    ("Gustavo Gutiérrez, sacerdote", "Expresar solidaridad con los pobres e intentar cambiar su situación."),
    ("Samuel Barber, compositor (a los 9 años)", "Ser compositor."),
    ("Del curso del autor", "Ser un caballero."),
    (
        "Del curso del autor",
        "Estar listo para alguien cuando me necesite, porque he recibido tanta ayuda y "
        "amor de otras personas cuando las necesité.",
    ),
    (
        "Del curso del autor",
        "Estudiar y comprender mejor la naturaleza y luego dar ese conocimiento a otros. "
        "Estar más cerca de mi pareja.",
    ),
]

# Ejemplos de los tres anillos (diapositivas 5, 21 y 22 del curso).
SER_EJEMPLOS = [
    "Ser un hombre de familia",
    "Ser un gran maestro",
    "Ser un buscador de la verdad",
    "Ser un líder visionario",
    "Ser un buen amigo",
    "Ser un defensor de las artes",
    "Ser un ciudadano comprometido con el mundo",
    "Ser alegre",
]
HACER_EJEMPLOS = ["positivo", "escucha", "conectado", "empático", "calmado", "de mente abierta", "enérgico", "generoso"]
ACCION_EJEMPLOS = [
    "Ver lo positivo en el estrés",
    "Juego de no interrumpir",
    "Clases de baile",
    "Asumir buena intención",
    "Meditación de bondad amorosa",
    "¡Leer!",
    "Practicar S.P.A.C.E.",
    "Lista de prioridades para dar",
]

# ---------------------------------------------------------------------------
# Frases cortas del libro (una al día en Inicio)
# ---------------------------------------------------------------------------
FRASES = [
    ("Cuando un hombre no sabe a qué puerto se dirige, ningún viento es el viento correcto.", "Séneca (cap. 6)"),
    ("Deja que tu propósito sea grande, elevado, ¡inclusive descabellado!", "Victor J. Strecher (cap. 3)"),
    ("Es tu huella digital. Tu ADN.", "Sobre tu propósito (cap. 3)"),
    ("La afirmación de los valores centrales parece «abrir nuestra mente» al cambio.", "Victor J. Strecher (cap. 3)"),
    ("Por ahora… solo consigue un propósito.", "Victor J. Strecher (cap. 14)"),
    ("La naturaleza específica de tu propósito es menos importante que el hecho de tener uno.", "Victor J. Strecher (cap. 14)"),
    ("Tu propósito puede cambiar fácilmente.", "Victor J. Strecher (cap. 14)"),
    ("Somos quienes elegimos ser, así que debemos ser muy cuidadosos con quienes elegimos ser.", "Victor J. Strecher (cap. 14)"),
    ("Vivir con propósito es un proceso dinámico que requiere energía y fuerza de voluntad.", "Victor J. Strecher (cap. 14)"),
    ("El «por qué» es más importante que el «cómo».", "Sobre la actividad (cap. 10)"),
    ("La necesidad es la madre de la invención, y el propósito es la madre de la necesidad.", "Victor J. Strecher (cap. 11)"),
    ("No te conviertas en una víctima de tu pasado.", "Victor J. Strecher (cap. 13)"),
    ("El propósito va de la mano de la esperanza.", "Victor J. Strecher (cap. 13)"),
    ("Tengo mucho que hacer antes de morir.", "Victor J. Strecher (cap. 14)"),
    ("La vida que recibimos no es corta, sino que la hacemos corta.", "Séneca (cap. 14)"),
    ("Mientras vives, mientras está en tu poder, sé bueno.", "Marco Aurelio (cap. 5)"),
    ("Actúas como mortal en todo lo que temes, ¡y como inmortal en todo lo que deseas!", "Séneca (cap. 5)"),
    ("Si solo te sientas y observas, verás qué tan inquieta está tu mente.", "Steve Jobs (cap. 9)"),
    ("La resiliencia, como tantas otras cosas, fluye del propósito.", "Victor J. Strecher (cap. 12)"),
    ("El propósito en la vida se ocupa de lo que más valoramos; vivir con propósito, de si estamos viviendo para lo que más importa.", "Victor J. Strecher (cap. 3)"),
]

# ---------------------------------------------------------------------------
# El marco del libro (cap. 14, «Lo que sabemos»)
# ---------------------------------------------------------------------------
MARCO = (
    "Vivir con propósito es un proceso dinámico. El propósito es el puerto; la energía "
    "es el viento en las velas y la fuerza de voluntad es el timón. Los cinco hábitos "
    "SPACE dan esa energía y esa fuerza de voluntad cada día, y el propósito, a su vez, "
    "devuelve más energía y fuerza de voluntad."
)

LO_QUE_SABEMOS = [
    "Un propósito fuerte y trascendente es bueno para la salud y el bienestar, y protege contra la enfermedad y la muerte.",
    "El propósito es una meta de alto nivel (lo cual motiva) y profundamente valorada (lo cual también motiva).",
    "El tipo de valores que forman un propósito importa.",
    "Un propósito fuerte y trascendente reduce la defensiva ante el cambio.",
    "Tu propósito podría ser revelado por Dios… o podría no serlo.",
    "Vivir con propósito es un proceso dinámico que requiere energía y fuerza de voluntad.",
    "Cinco conductas positivas que mejoran la energía y la fuerza de voluntad son dormir, presencia, actividad, creatividad y comer bien (SPACE).",
    "Vivir con propósito no es una aspiración solo para quienes tienen recursos: es para todos.",
]

# ---------------------------------------------------------------------------
# SPACE (parte tres del libro)
# ---------------------------------------------------------------------------
SPACE = {
    "S": {
        "letra": "S",
        "nombre": "Sueño",
        "ingles": "Sleep",
        "capitulo": "Cap. 8",
        "resumen": "Dormir bien",
        "por_que": [
            "El sueño restaura el sistema inmunitario, consolida la memoria y, al despertar, "
            "te da más autocontrol. Dormir mal es un factor de riesgo del tamaño de fumar, "
            "comer mal o no moverse.",
        ],
        "numeros": [
            "Lo normal son 7 a 8 horas; la gran mayoría necesitamos al menos 7 para tener buena energía y fuerza de voluntad.",
            "Apaga las pantallas al menos una hora antes de acostarte.",
            "Los expertos sugieren mantener el cuarto entre 16 y 19 °C (60 a 67 °F).",
            "Una siesta de apenas 6 minutos ya mejora la memoria.",
        ],
        "consejos": [
            ("Tu conducta", [
                "El dormitorio es el cuarto de dormir: úsalo solo para dormir y tener relaciones, no para televisión, correos, videojuegos u otras tecnologías.",
                "Las computadoras y las pantallas emiten luz azul, que suprime la melatonina: apágalas al menos una hora antes de acostarte.",
                "El alcohol puede ayudarte a quedarte dormido, pero provoca «mini resacas» durante la noche e interrumpe los ciclos normales del sueño: amaneces agotado.",
                "Limita lo que bebes de cualquier cosa antes de dormir, para no levantarte al baño.",
                "La melatonina, de venta libre y barata, puede ayudarte a dormir más rápido y despertar fresco.",
                "La actividad física es buena para dormir, pero no demasiado cerca de la hora de acostarte: el cuerpo se activa.",
                "No te acuestes con hambre.",
            ]),
            ("Tu entorno", [
                "Salvo que trabajes de noche, procura luz natural durante el día y oscuridad por la noche: sostiene tu reloj biológico.",
                "Mantén el dormitorio silencioso, oscuro, cómodo y fresco.",
                "Apaga el sonido, e incluso el vibrador, del teléfono.",
                "No compartas la cama con mascotas: se mueven y dan calor.",
                "Los tapones para oídos bloquean el ruido de afuera y amplifican el sonido de tu respiración.",
                "Prueba bajar un poco el termostato y mira si duermes mejor (16 a 19 °C).",
                "Quizá es hora de una almohada nueva: prueba formas, tamaños y firmeza hasta dar con la indicada.",
            ]),
            ("Tus emociones", [
                "Para vaciar la mente, recorre mentalmente tu día anterior o el siguiente, despacio y con todo detalle. ¿Suena aburrido? Ese es el punto.",
                "Usa ruido blanco: el sonido del mar o del viento en los árboles tapa las distracciones (hay aplicaciones para eso).",
                "Encoge los dedos de los pies, sostenlos unos segundos y suéltalos: relaja los músculos y desvía la atención.",
                "Respira así: inhala por la nariz contando hasta 4, sostén contando hasta 7 y exhala por completo contando hasta 8. Y repite.",
                "Consejo secreto: pon la radio con temporizador de apagado en una emisora que apenas se oiga, durante 30 a 45 minutos.",
            ]),
        ],
    },
    "P": {
        "letra": "P",
        "nombre": "Presencia",
        "ingles": "Presence",
        "capitulo": "Cap. 9",
        "resumen": "Estar aquí y ahora",
        "por_que": [
            "Presencia es prestar atención de forma sostenida: a propósito, en el momento "
            "presente y sin juzgar. Ocurre cuando la mente está vacía y estás completamente "
            "atento a lo que pasa ahora. La meditación, el yoga, el tai chi y el qigong "
            "aumentan la energía y la fuerza de voluntad.",
        ],
        "numeros": [
            "Empieza con unos 5 minutos de meditación al día; en unas semanas puedes llegar a 20 minutos, dos veces al día.",
            "Doscientas sobrevivientes de cáncer de mama hicieron 90 minutos de yoga dos veces por semana durante 12 semanas: más energía y menos inflamación.",
        ],
        "consejos": [
            (None, [
                "Vuelve al momento con la respiración: inhala en 5 a 7 segundos y exhala en 7, empezando desde el abdomen.",
                "Saborea una sola cosa; la mente suele ir saltando de un lado a otro.",
                "Elige una actividad mínima del día (ponerte los zapatos, ver el clima, usar hilo dental) y deja que llene toda tu atención; luego déjala ir.",
                "¿Tienes medio minuto? Aprévéchalo: 30 segundos de respiración atenta, 7 al inhalar y 7 al exhalar.",
                "Antes de la primera probada de una comida, despeja la mente y saborea con todos los sentidos.",
                "Esta noche, siéntate (no te acuestes) 15 minutos extra antes de dormir, respira lento y siente tu cuerpo.",
                "Da un «paseo de a peso»: camina sin destino ni plan y descubre algún lugar nuevo a la vuelta de la esquina.",
                "¿Te sientes crítico? Prueba el perdón y ponte en los zapatos del otro.",
                "Pretende que la gravedad se acaba de triplicar y siente el cuerpo pegado al piso.",
                "Escribe una nota de gracias mental para alguien que mejora tu vida; si tienes tiempo, mándala de verdad.",
                "Disfruta las posibilidades del momento presente: el presente es todo lo que tenemos.",
                "Da 10 respiraciones lentas, sin ningún propósito, con la mente abierta a lo que aparezca.",
                "Camina como si te importara: ni rápido ni lento, firme y derecho; siente el suelo y el ritmo de tus pasos junto con la respiración.",
                "Haz un «ayuno de pantallas» de vez en cuando, quizá una vez al día.",
                "Entrena la presencia como un músculo: un minuto entero observando el objeto más simple que tengas a la mano, sin juzgar.",
                "Consejo secreto: no te permitas una copa de alcohol hasta haber meditado ese día.",
            ]),
        ],
    },
    "A": {
        "letra": "A",
        "nombre": "Actividad",
        "ingles": "Activity",
        "capitulo": "Cap. 10",
        "resumen": "Mover el cuerpo",
        "por_que": [
            "Cualquier actividad física aumenta las reservas de energía. El «por qué» "
            "importa más que el «cómo»: quienes se mueven por bienestar participan más "
            "que quienes lo hacen por bajar de peso o por salud. «Sin placer no hay "
            "ganancia»: elige lo que disfrutes.",
        ],
        "numeros": [
            "Un buen plan combina cuatro tipos de ejercicio: aeróbico (en sesiones de al menos 10 minutos), resistencia, flexibilidad y equilibrio.",
            "Empieza con una meta de pasos no muy difícil, quizá 7,500 al día, y súbela poco a poco (10,000 es una meta común).",
            "Cuidado con el «papa de sofá activo»: pasar sentado casi todo el día daña la salud aunque hagas ejercicio.",
        ],
        "consejos": [
            (None, [
                "Ve menos televisión, o sé selectivo: grábala y rara vez véala en vivo.",
                "En los comerciales, silencia y haz 5 minutos de flexiones, saltos y sentadillas.",
                "¿Vas a hablar 30 minutos por teléfono? Si la otra persona es de tu ciudad, salgan a caminar; si no, póntete los tenis y camina mientras hablas.",
                "Estaciónate lejos de la entrada: toma la distancia más larga entre dos puntos.",
                "Agenda tu próxima reunión «en movimiento»: caminando con tus colegas.",
                "Trata tu entrenamiento como una cita con tu jefe o tu doctor: ponlo en el calendario y cúmplelo pase lo que pase.",
                "¿Café con un amigo? Pídelo para llevar y caminen; además tomas sol.",
                "Consigue un contador de pasos (hay desde 95 centavos) o usa el de tu teléfono. Empieza con una meta no muy difícil, quizá 7,500 pasos al día, y súbela poco a poco.",
                "Medir motiva: «Con una caminata más después de la cena llego a los 10 mil pasos».",
                "Programa una alarma cada hora en el trabajo; cuando suene, levántate 5 minutos a estirarte o caminar rápido.",
                "Sé «esa persona»: usa las escaleras en vez del elevador.",
                "Cocina con música alegre; solo deja el cuchillo antes de bailar.",
                "Únete a una caminata o carrera de 5K para una causa, o ayuda a construir una casa o limpiar un parque: la actividad que trasciende da mucha energía.",
                "¿No puedes caminar todo el camino al trabajo? Camina una parte: elige el estacionamiento o la parada que no sea la más cercana.",
                "No necesitas hacer todo el ejercicio de una sola vez: mete varios intervalos de 10 minutos.",
                "Hazte compañero de entrenamiento de un amigo: da motivación y compromiso.",
                "¿Vas a caminar a algún lugar? Apura el paso, como si llevaras prisa a algún lugar muy importante.",
                "Después de un día sin actividad, una ráfaga breve de acción te cambia el ánimo en seguida.",
            ]),
        ],
    },
    "C": {
        "letra": "C",
        "nombre": "Creatividad",
        "ingles": "Creativity",
        "capitulo": "Cap. 11",
        "resumen": "Crear cosas nuevas",
        "por_que": [
            "La creatividad empieza con un propósito. Un esfuerzo creativo tiene dos "
            "elementos: novedad y utilidad. De los cinco hábitos SPACE, la creatividad es "
            "el que recibe la calificación diaria más baja: en promedio, 2 sobre 5.",
        ],
        "numeros": [
            "Solo 52 % de las personas se considera creativa, y menos de 40 % siente estar aprovechando su potencial creativo.",
            "Más de 400 universitarios siguieron su dieta durante 13 días: comer más frutas y verduras se asoció con más propósito en la vida y más creatividad.",
        ],
        "consejos": [
            (None, [
                "Sé empático: desplaza tu perspectiva a la de la otra persona.",
                "Compra un cuaderno de dibujo y lápices; unos minutos al día mejoran tanto el dibujo como la observación.",
                "Ten el color azul a la vista: estimula la creatividad.",
                "¿Estás atascado? Pregúntate cómo lo abordaría tu mejor amigo, un científico, un poeta, un niño de 6 años o tu perro.",
                "Aprende una habilidad nueva, de la A a la Z, y rodéate de principiantes entusiastas.",
                "¿Se te congeló la mente? Muévete: camina, lleva una carta al correo, compra leche, estírate.",
                "Juega: ten a la mano un resorte, bloques o un dinosaurio de cuerda.",
                "Despeja el desorden: las pequeñas molestias diarias tapan la vista grande y gastan fuerza de voluntad.",
                "Convive con personas reales que sean diferentes a ti.",
                "Haz un collage con revistas viejas y tenlo a la vista para que siga fresco.",
                "Amplía tu vocabulario con un «palabra del día».",
                "Usa aromas: el romero, la canela y la vainilla ayudan a concentrarse y crear.",
                "Impulsos baratos: boletos dos por uno al teatro, cocina con un ingrediente que nunca uses, compra un ukelele usado, toma una clase de yoga.",
                "Rompe patrones: haz todo con la mano izquierda un día, encuentra una estación de radio nueva, lee el primer capítulo de un libro que esperas odiar, llama a un viejo amigo.",
                "Rodéate de gente joven y descubre cómo crea.",
                "Si las ideas no llegan, salta a algo completamente distinto y vuelve fresco.",
            ]),
        ],
    },
    "E": {
        "letra": "E",
        "nombre": "Alimentación",
        "ingles": "Eating",
        "capitulo": "Cap. 12",
        "resumen": "Comer para tener energía",
        "por_que": [
            "Qué comes, cuánto y cuándo le da forma a tu energía y a tu fuerza de "
            "voluntad. El cerebro es el 2 % del peso corporal pero gasta el 20 % de la "
            "energía. La mejor forma de liberar glucosa lenta y constante es comer "
            "alimentos de carga glucémica baja, como los de la dieta mediterránea.",
        ],
        "numeros": [
            "Fórmula del plato: la mitad de verduras, una cuarta parte de proteína y el resto de un almidón saludable.",
            "Un juez concedía el 65 % de las libertades después de desayunar y casi ninguna justo antes de comer.",
            "La dieta mediterránea: aceite de oliva, pescado y aves, muchos vegetales; la carne roja como condimento y casi sin mantequilla ni azúcar refinada.",
        ],
        "consejos": [
            (None, [
                "Come despacio: haz pausas para revisar qué tan satisfecho estás y deja el tenedor después de cada bocado.",
                "Fórmula del plato: mitad de verduras, un cuarto de proteína (pescado, carne magra, frijoles, lentejas) y el resto de un almidón saludable (papa, arroz, pasta).",
                "Come ligero y seguido: mantiene la glucosa estable, sin picos ni caídas.",
                "Controla las porciones con platos y vasos más pequeños: comemos con los ojos.",
                "Evita hacer varias cosas en la mesa: las distracciones hacen que comas en automático.",
                "Dale sabor sin culpa: limón al melón, vinagre balsámico y albahaca al tomate, un seviche vegetariano de limón.",
                "«Maneja con la mitad superior del tanque»: que cada comida alcance solo para las próximas horas.",
                "Toma agua, con un poco de jugo de fruta si quieres, en lugar de refresco.",
                "Deja los carbohidratos poco saludables y cárgate de frijoles: traen proteína y fibra.",
                "La fibra es tu amiga: granos enteros, frutas, verduras, frijoles, chícharos y nueces.",
                "Haz de la cena una ceremonia: ambiente, luces bajas y cada bocado saboreado.",
                "Educa tu diente dulce: una pieza de fruta madura o un cuadro de chocolate oscuro, comido lo más despacio posible.",
                "Detecta el azúcar escondida en la lista de ingredientes: jarabe de maíz de alta fructosa, jarabe de caña y nombres que terminan en «-osa».",
                "Baja el azúcar refinada por fases, no de golpe: hacerlo de golpe causa baja energía, temblores y dolor de cabeza.",
                "La canela endulza de forma natural y ayuda a regular el azúcar en la sangre y el apetito: agrégala al yogur, al café o a los guisos.",
                "Un sabor nuevo necesita de 10 a 20 intentos para acostumbrarse.",
                "Toma un vaso de agua antes de cada comida: te llena, te hidrata y mejora tu piel.",
                "Contra las porciones gigantes, pide la caja para llevar al hacer el pedido.",
                "Cambios más saludables: coliflor en vez de papa, yogur sin grasa en vez de crema, puré de manzana sin azúcar en vez de azúcar.",
                "¿Antojo de refresco? Toma agua con gas: incluso el de dieta está lleno de cosas que no quieres.",
                "Come vegetariano al menos una comida a la semana: despierta la creatividad en la cocina y ahorra.",
                "Lleva tu lunch: suele ser más saludable y equilibrado que un restaurante.",
                "Prefiere las grasas no saturadas (nueces, semillas, granos, pescado) sobre las saturadas (carne y lácteos).",
                "Compra en el perímetro del súper: lo fresco está en los bordes y lo procesado, en los pasillos.",
                "Cuando puedas, elige productos locales y de temporada.",
            ]),
        ],
    },
}

LETRAS_SPACE = ["S", "P", "A", "C", "E"]

# SPACE es el acrónimo en inglés del libro; en español los nombres no sacan
# las mismas iniciales (Alimentación empieza con A), así que se aclara.
SPACE_NOTA = (
    "SPACE es el acrónimo en inglés del libro: Sleep, Presence, Activity, Creativity, "
    "Eating (sueño, presencia, actividad, creatividad, alimentación)."
)

# ---------------------------------------------------------------------------
# Meditaciones guiadas (cap. 9)
# ---------------------------------------------------------------------------
MED_RESPIRACION = [
    "Busca un lugar cómodo para sentarte, en una silla o en el piso. Cierra los ojos. Tómate unos momentos para solo estar, notando los sonidos, los olores y las sensaciones. Cuando te sientas asentado, vuelve tu atención a la respiración.",
    "Nota cómo tu cuerpo inhala y exhala de forma automática y sin esfuerzo.",
    "No trates de manejar tu respiración. Siente el aire entrando y saliendo por la nariz y el movimiento fácil y natural de tu cuerpo.",
    "Si usas un mantra, empieza a repetirlo despacio en tu cabeza.",
    "Tu mente se irá de vez en cuando. Es una parte importante de la meditación: cuando lleguen pensamientos, sentimientos o sensaciones que no invitaste, reconócelos y déjalos subir como burbujas en el agua. Luego devuelve con suavidad tu atención a la respiración o al mantra.",
    "Cuando termines, quédate un minuto con los ojos cerrados antes de abrirlos, levantarte despacio y volver a tu rutina.",
    "Empieza con unos 5 minutos al día. Si te ayuda a aclarar y descansar la mente, en un par de semanas puedes subir a 20 minutos, dos veces al día.",
]

MED_BONDAD = [
    "Siéntate cómodo, en una silla o en el piso, y cierra los ojos. Asiéntate y vuelve tu atención a la respiración.",
    "Nota cómo tu cuerpo inhala y exhala sin esfuerzo.",
    "No manejes la respiración: siente el aire entrar y salir.",
    "Imagínate en un lugar hermoso. Mientras respiras, di para ti: «Que yo sea feliz y esté libre de sufrimiento». Puedes usar otras frases, como «salud» o «fuerza», o crear la tuya.",
    "Ahora imagina que entra alguien a quien quieres mucho. Dile en tu mente: «Que seas feliz y estés libre de sufrimiento».",
    "Sigue con una persona neutral, que no te caiga ni bien ni mal: el cajero del banco, una mesera. «Que seas feliz y estés libre de sufrimiento».",
    "Sigue con una persona que te provoque antipatía. «Que seas feliz y estés libre de sufrimiento».",
    "Por último, extiende ese cariño al mundo entero, a todos los seres vivos: «Que todos los seres sean felices y estén libres de sufrimiento».",
    "Tómate un minuto con los ojos cerrados antes de volver a tu rutina.",
]

# ---------------------------------------------------------------------------
# Ejercicios sueltos del libro (cap. 2 a 14)
# ---------------------------------------------------------------------------
EJERCICIOS = {
    "ladrillo": {
        "titulo": "La prueba del ladrillo",
        "fuente": "Cap. 11 · Creatividad",
        "texto": (
            "Piensa en un ladrillo (real o imaginado) y escribe todo lo que podrías hacer "
            "con él, dejando a un lado golpear a alguien en la cabeza. Los psicólogos miden "
            "la creatividad por el número y la novedad de los usos."
        ),
        "referencia": (
            "En los talleres del autor suelen salir de 5 a 8 usos. Un grupo de arquitectos "
            "de Omaha llegó a 37."
        ),
        "preguntas": [
            "¿Te consideras una persona creativa?",
            "¿Qué tan creativo fuiste el año pasado?",
            "¿Y en las últimas 24 horas?",
        ],
    },
    "que_haria": {
        "titulo": "¿Qué haría…?",
        "fuente": "Cap. 3 · «What Would Bogie Do?»",
        "texto": (
            "Todos necesitamos personas dignas a las que mirar hacia arriba y preguntarles: "
            "«¿Qué haría?». Elige a alguien de tu lista del paso 2 y responde."
        ),
    },
    "lapida_rapida": {
        "titulo": "La prueba rápida de la lápida",
        "fuente": "Cap. 3 · «The Headstone Test»",
        "texto": (
            "Cuando estés en conflicto entre dos propósitos, o persiguiendo algo que te "
            "obsesiona, pregúntate: «¿Quiero que esto aparezca en mi lápida?»."
        ),
        "preguntas": [
            "¿Quieres ser la persona más rica del panteón?",
            "¿La más atractiva del panteón?",
        ],
    },
    "sin_otra_vida": {
        "titulo": "El juego de «Sin otra vida»",
        "fuente": "Cap. 5 · Comprender nuestra leyenda personal",
        "texto": (
            "Supón que cuando mueras tu conciencia desaparece por completo y los átomos de "
            "tu cuerpo se convierten en otras cosas. No hay cielo, ni reencarnación, ni "
            "campo de golf. Nada. Pregúntate: ¿vivirías tu vida de manera distinta?"
        ),
    },
    "distraido": {
        "titulo": "¿Te distraen las cosas de afuera?",
        "fuente": "Cap. 2 · Orígenes del propósito",
        "texto": (
            "Hoy la mayoría no sentimos un oráculo dentro de nosotros: nos distraen las "
            "cosas de afuera, incluida la «crisis de la semana». Considéralo en tu propia "
            "vida: ¿te distraen las cosas de afuera?"
        ),
    },
    "trascendente": {
        "titulo": "¿Qué tan «tú trascendente» eres?",
        "fuente": "Cap. 4 · «Transcendent You»",
        "texto": (
            "¿Tus conversaciones se van en tus análisis de laboratorio o en quejas sobre "
            "meseros groseros, vendedores desatentos o ese pariente que siempre te está "
            "faltando al respeto?"
        ),
    },
    "tiempo_rol": {
        "titulo": "Revisión del tiempo por rol",
        "fuente": "Cap. 3 · «Different Goals for Different Roles»",
        "texto": (
            "Si descubres que dedicas demasiado tiempo a un aspecto de tu propósito (por "
            "ejemplo, el trabajo) en detrimento de otro (por ejemplo, la familia), "
            "pregúntate si de verdad es lo que quieres estar haciendo."
        ),
        "pregunta_final": "Si no lo es, ¿por qué lo haces?",
    },
    "valor_mas_importante": {
        "titulo": "Escribe sobre tu valor más importante",
        "fuente": "Cap. 3 · «Values Affirmation»",
        "texto": (
            "Escribe sobre tu valor más importante y por qué es significativo para ti. En "
            "los estudios, quien afirma sus valores siente amor, conexión y empatía, y se "
            "vuelve menos defensivo ante el cambio."
        ),
        "referencia": (
            "En un experimento con galletas, quienes escribieron sobre valores "
            "trascendentes (empatía, apoyo a otros, comunidad) comieron en promedio 3; "
            "sobre valores de imagen (poder, fama, riqueza), 5; y el grupo que escribió de "
            "su rutina, 8."
        ),
    },
    "energia": {
        "titulo": "Las preguntas de la energía",
        "fuente": "Cap. 6 · «The Right Energy»",
        "texto": (
            "En una escala de 1 a 7, ¿dónde estuvo tu nivel de energía en las últimas 24 "
            "horas? ¿Estuviste «en llamas» o «agotado»? ¿Entusiasmado y concentrado en lo "
            "que hacías? ¿Tu energía duró todo el día o te quedaste sin vapor en el camino?"
        ),
        "pregunta_final": "¿Fue la energía correcta: dirigida a tu propósito, o regada en la neblina de hacer varias cosas a la vez?",
    },
}

# ---------------------------------------------------------------------------
# Tormentas y resiliencia (caps. 13 y 14)
# ---------------------------------------------------------------------------
TORMENTAS = {
    "que_son": (
        "Las tormentas son el estrés, el miedo, los traumas y las pérdidas. La resiliencia "
        "fluye del propósito: quien tiene un propósito fuerte interpreta su pasado como "
        "lecciones, tiene menos miedo y puede «romperse abierto» y crecer."
    ),
    "pasos": [
        "Mira tu pasado a través de tu propósito: convierte tu historia en lecciones.",
        "Deja de tener miedo y empieza a ser tú mismo: afirmar tus valores centrales reduce la respuesta de miedo ante la amenaza.",
        "Si algo rompió tu mundo, permite que te obligue a reexaminar cómo lo ves: puede ser una buena cosa y darte un «nuevo propósito».",
        "Cambia y persiste: acepta el estresor cambiando tu percepción (luchar contra cada uno es como debatirse en arena movediza) y persiste en la búsqueda de una meta, la esperanza de una vida mejor.",
        "¿Lo viviste como amenaza o como reto? Quienes ven la adversidad como un reto crecen más.",
    ],
    "proposito_elastico": (
        "El propósito es elástico: puedes refinarlo, actualizarlo, editarlo, ampliarlo, "
        "reducirlo o rehacerlo cuando quieras."
    ),
}
