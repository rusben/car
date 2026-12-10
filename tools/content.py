"""Contenido de la enciclopedia. Cada capítulo tiene temas; cada tema puede llevar una imagen (clave de data/credits.json)."""

CHAPTERS = [
  {
    "id": "historia", "title": "Historia", "kicker": "De 1886 a hoy",
    "intro": "En poco más de un siglo, el automóvil pasó de ser un triciclo de 0,75 CV a una máquina conectada que puede moverse sola. Estos son algunos de los momentos que lo cambiaron todo.",
    "topics": [
      {"title": "El Benz Patent-Motorwagen", "img": "benz", "body": [
        "En enero de 1886, Carl Benz patentó un vehículo de tres ruedas propulsado por un motor monocilíndrico de cuatro tiempos y gasolina. Se considera el primer automóvil práctico de la historia: desarrollaba unos 0,75 CV y alcanzaba 16 km/h.",
        "En 1888, Bertha Benz condujo el vehículo 106 km entre Mannheim y Pforzheim sin avisar a su marido. Fue el primer viaje largo en automóvil y la mejor campaña publicitaria posible.",
      ]},
      {"title": "El Ford Model T y la producción en cadena", "img": "fordt", "body": [
        "El Ford T (1908) llevó el coche a las masas. A partir de 1913, la cadena de montaje móvil redujo el tiempo de fabricación de más de 12 horas a unos 90 minutos, y el precio bajó hasta hacerlo asequible para sus propios obreros.",
        "Se fabricaron más de 15 millones de unidades. Su lógica industrial —piezas intercambiables, trabajo especializado y producción masiva— sigue definiendo la industria del automóvil.",
      ]},
      {"title": "El coche del siglo XXI", "img": "tesla", "body": [
        "Hoy un coche es tanto electrónica como mecánica: decenas de centralitas, sensores, software actualizable a distancia y, cada vez más, propulsión eléctrica.",
        "La Unión Europea ha fijado que a partir de 2035 los turismos nuevos no podrán emitir CO₂ por el escape. Sin embargo, el parque actual sigue dominado por motores de combustión, por lo que entender cómo funcionan continúa siendo imprescindible.",
      ]},
    ],
  },
  {
    "id": "motor", "title": "El motor", "kicker": "Combustión interna",
    "intro": "Un motor de combustión interna convierte la energía química del combustible en movimiento. Lo hace quemando una mezcla de aire y combustible dentro de un cilindro cerrado y aprovechando la presión de los gases.",
    "topics": [
      {"title": "El ciclo de cuatro tiempos", "img": "fourstroke", "body": [
        "Casi todos los motores de coche funcionan según el ciclo Otto de cuatro tiempos. Cada ciclo necesita dos vueltas del cigüeñal:",
        ["<b>Admisión</b>: el pistón baja y la válvula de admisión abierta deja entrar aire (o mezcla aire-combustible).",
         "<b>Compresión</b>: las válvulas se cierran y el pistón sube comprimiendo la mezcla.",
         "<b>Explosión (expansión)</b>: la bujía hace saltar una chispa; la combustión empuja el pistón hacia abajo. Es el único tiempo que produce trabajo.",
         "<b>Escape</b>: el pistón sube de nuevo y expulsa los gases quemados por la válvula de escape."],
        "Para que el motor gire de forma suave se combinan varios cilindros (habitualmente 3, 4 o 6) cuyas explosiones están desfasadas.",
      ]},
      {"title": "Bloque y culata", "img": "block", "body": [
        "El bloque es la pieza principal del motor: contiene los cilindros y los conductos de refrigeración y lubricación. Tradicionalmente era de hierro fundido; hoy la mayoría se fabrican en aleación de aluminio para reducir peso.",
        "Sobre el bloque se atornilla la culata, que cierra los cilindros por arriba y aloja las válvulas, los árboles de levas y las bujías o inyectores. Entre ambos, una junta de culata garantiza la estanqueidad.",
      ]},
      {"title": "Pistón y biela", "img": "piston", "body": [
        "El pistón se desliza dentro del cilindro y recibe directamente la presión de la combustión. Unos segmentos (anillos) en su contorno sellan la cámara y evitan que el aceite pase a ella.",
        "La biela une el pistón con el cigüeñal: transmite el empuje y transforma el movimiento rectilíneo alternativo del pistón en movimiento de giro.",
      ]},
      {"title": "El cigüeñal", "img": "crankshaft", "body": [
        "El cigüeñal es un eje con codos (muñequillas) donde se articulan las bielas. Al recibir los empujes de los pistones, gira y entrega el par motor al volante de inercia y, desde allí, a la transmisión.",
        "Sus contrapesos equilibran las masas en movimiento y reducen vibraciones. Es una pieza forjada o fundida y mecanizada con gran precisión.",
      ]},
      {"title": "La distribución: árbol de levas y válvulas", "img": "camshaft", "body": [
        "La distribución abre y cierra las válvulas en el momento justo. Un árbol de levas, movido por el cigüeñal mediante correa, cadena o engranajes, gira a la mitad de su velocidad; cada leva empuja una válvula para abrirla y un muelle la vuelve a cerrar.",
        "Los motores modernos suelen tener dos árboles en cabeza (DOHC), cuatro válvulas por cilindro y <b>distribución variable</b>, que adapta los tiempos de apertura a las revoluciones para ganar potencia y reducir consumo.",
      ]},
      {"title": "Lubricación y refrigeración", "img": "dipstick", "body": [
        "El aceite forma una película entre las piezas móviles para reducir el rozamiento y el desgaste, y además ayuda a refrigerar y limpiar. Una bomba lo hace circular desde el cárter; un filtro retiene las impurezas. Su nivel se comprueba con la varilla.",
        "La combustión genera mucho calor. Un circuito de líquido refrigerante (agua con anticongelante) recorre el bloque y la culata, impulsado por una bomba, y cede el calor al aire en el radiador. El termostato regula la temperatura para que el motor trabaje en torno a 90 °C.",
      ]},
      {"title": "El motor diésel", "img": "diesel", "body": [
        "El motor diésel no tiene bujías: comprime solo aire con una relación muy alta (de 15:1 a 20:1), lo que lo calienta por encima de 500 °C. Al inyectar el gasóleo, se inflama espontáneamente.",
        "Es más eficiente y ofrece más par a bajas vueltas que el de gasolina, pero genera óxidos de nitrógeno (NOx) y partículas. Por eso los diésel actuales necesitan filtro de partículas y sistemas de reducción catalítica con AdBlue.",
      ]},
    ],
  },
  {
    "id": "alimentacion", "title": "Alimentación y escape", "kicker": "Aire, combustible y gases",
    "intro": "Para quemar bien el combustible hace falta la proporción justa de aire: unos 14,7 kg de aire por cada kilo de gasolina. Cómo se consigue esa mezcla ha evolucionado de la mecánica pura a la electrónica.",
    "topics": [
      {"title": "El carburador (historia)", "img": "carburetor", "body": [
        "Durante casi un siglo, el carburador preparó la mezcla aprovechando el efecto Venturi: al pasar el aire por un estrechamiento aumenta su velocidad, baja la presión y aspira gasolina por un surtidor calibrado.",
        "El pedal del acelerador mueve una mariposa que regula la cantidad de mezcla que entra. Era un sistema sencillo pero impreciso; desapareció de los coches nuevos en los años 90, sustituido por la inyección.",
      ]},
      {"title": "La inyección electrónica", "img": "injector", "body": [
        "Hoy una centralita electrónica (ECU) calcula en cada ciclo cuánto combustible inyectar, a partir de sensores de caudal de aire, temperatura, posición del acelerador y la sonda lambda del escape.",
        "En la <b>inyección directa</b>, el inyector pulveriza la gasolina dentro del cilindro a más de 200 bar, lo que mejora el rendimiento y reduce el consumo. El acelerador ya no tira de un cable: es electrónico (<i>drive-by-wire</i>).",
      ]},
      {"title": "Common rail en los diésel", "img": "commonrail", "body": [
        "El sistema common rail mantiene el gasóleo en un conducto común (rampa) a presiones de hasta 2.500 bar. Cada inyector, controlado electrónicamente, puede realizar varias inyecciones por ciclo.",
        "Esas preinyecciones y postinyecciones hacen que el diésel moderno sea mucho más silencioso, potente y limpio que los antiguos de inyección mecánica.",
      ]},
      {"title": "Colectores de admisión y escape", "img": "manifold", "body": [
        "El colector de admisión reparte el aire entre los cilindros; su forma y longitud influyen en el llenado y, por tanto, en la potencia. El de escape recoge los gases calientes de cada cilindro y los conduce hacia el catalizador y el silenciador.",
      ]},
      {"title": "El turbocompresor", "img": "turbo", "body": [
        "El turbo aprovecha la energía de los gases de escape para mover una turbina, unida por un eje a un compresor que mete más aire en los cilindros. Más aire permite quemar más combustible y obtener más potencia con un motor pequeño.",
        "Esta idea, el <i>downsizing</i>, explica que hoy un motor de 1.0 litros y tres cilindros rinda como uno de 1.6 de hace veinte años. Un intercooler enfría el aire comprimido para aumentar su densidad.",
      ]},
      {"title": "El catalizador y las emisiones", "img": "catalyst", "body": [
        "El catalizador de tres vías es un panal cerámico recubierto de metales preciosos (platino, paladio, rodio). Convierte el monóxido de carbono, los hidrocarburos y los óxidos de nitrógeno en CO₂, agua y nitrógeno.",
        "Las normas europeas de emisiones (Euro 1 en 1992, hasta la actual Euro 7) han endurecido los límites progresivamente, obligando a incorporar filtros de partículas también en los motores de gasolina.",
      ]},
    ],
  },
  {
    "id": "electrico", "title": "Sistema eléctrico", "kicker": "Energía y encendido",
    "intro": "El sistema eléctrico arranca el motor, produce la chispa en los motores de gasolina y alimenta luces, centralitas y todos los equipos de confort y seguridad.",
    "topics": [
      {"title": "La batería", "img": "battery", "body": [
        "La batería de 12 V almacena energía química y la entrega como corriente eléctrica, sobre todo para el arranque. La mayoría siguen siendo de plomo-ácido; los coches con sistema start-stop usan versiones reforzadas AGM o EFB.",
        "No hay que confundirla con la batería de alta tensión de los eléctricos e híbridos, que mueve el vehículo (ver capítulo «El coche de hoy»).",
      ]},
      {"title": "El alternador", "img": "alternator", "body": [
        "Con el motor en marcha, el alternador —movido por una correa— genera la electricidad que consume el coche y recarga la batería. Produce corriente alterna que unos diodos rectifican a continua; un regulador mantiene la tensión en torno a 14 V.",
        "Sustituyó a la antigua dinamo en los años 60 porque es más ligero y carga incluso al ralentí.",
      ]},
      {"title": "El encendido: bobina y bujía", "img": "sparkplug", "body": [
        "En un motor de gasolina, la mezcla se inflama con una chispa. La bobina eleva los 12 V de la batería a más de 20.000 V y la bujía hace saltar el arco entre sus electrodos dentro del cilindro.",
        "Los antiguos sistemas con platinos, condensador y delco (distribuidor) han sido sustituidos por el encendido electrónico: hoy suele haber una bobina independiente sobre cada bujía, y la centralita decide el instante exacto de la chispa.",
      ]},
      {"title": "Bobinas de encendido", "img": "coil", "body": [
        "Una bobina es un transformador: un devanado primario de pocas espiras y uno secundario de miles. Al cortar bruscamente la corriente del primario, se induce en el secundario la alta tensión necesaria para la chispa.",
      ]},
      {"title": "Motor de arranque y start-stop", "img": "starter", "body": [
        "El motor de combustión no puede arrancar solo. El motor de arranque, un motor eléctrico potente, engrana con la corona del volante de inercia y lo hace girar hasta que el motor funciona por sí mismo.",
        "Los sistemas start-stop apagan el motor en las detenciones y lo vuelven a arrancar al soltar el freno; en los microhíbridos lo hace un alternador-arrancador más silencioso.",
      ]},
    ],
  },
  {
    "id": "transmision", "title": "Transmisión", "kicker": "Del motor a las ruedas",
    "intro": "La transmisión lleva el giro del motor hasta las ruedas, adaptando la velocidad y el par a cada situación: arrancar, subir una cuesta o circular por autopista.",
    "topics": [
      {"title": "El embrague", "img": "clutch", "body": [
        "El embrague conecta y desconecta el motor de la caja de cambios. Un disco con material de fricción queda prensado entre el volante motor y el plato de presión; al pisar el pedal se libera y el motor gira sin arrastrar las ruedas.",
        "Permite arrancar de forma progresiva y cambiar de marcha. En los automáticos, su función la realiza un convertidor de par o un embrague controlado electrónicamente.",
      ]},
      {"title": "La caja de cambios manual", "img": "gearbox", "body": [
        "La caja de cambios contiene parejas de engranajes de distinto tamaño. Las marchas cortas multiplican el par para arrancar; las largas permiten velocidad con el motor a pocas vueltas.",
        "Los sincronizadores igualan la velocidad de los engranajes antes de acoplarlos, para que el cambio sea suave y sin ruido.",
      ]},
      {"title": "Cambios automáticos y de doble embrague", "img": "dsg", "body": [
        "El cambio automático clásico usa un convertidor de par y trenes epicicloidales. Los de doble embrague (DSG y similares) tienen dos embragues: uno para las marchas pares y otro para las impares, de modo que la siguiente marcha ya está preparada y el cambio tarda milisegundos.",
        "Los coches eléctricos, en cambio, suelen tener una única relación: su motor ofrece par desde cero vueltas y gira hasta más de 15.000 rpm.",
      ]},
      {"title": "El diferencial", "img": "differential", "body": [
        "En una curva, la rueda exterior recorre más distancia que la interior. El diferencial, un conjunto de engranajes cónicos, reparte el par entre ambas permitiendo que giren a distinta velocidad.",
        "Los vehículos 4x4 tienen además un diferencial central o un embrague que reparte la fuerza entre los ejes delantero y trasero.",
      ]},
      {"title": "La dirección", "img": "steering", "body": [
        "El sistema más común es la cremallera: un piñón en el extremo de la columna de dirección mueve lateralmente una barra dentada que, mediante bieletas, orienta las ruedas.",
        "La asistencia hidráulica ha sido sustituida casi por completo por la <b>dirección asistida eléctrica</b>, que consume menos y permite funciones como el aparcamiento automático o el mantenimiento de carril.",
      ]},
    ],
  },
  {
    "id": "chasis", "title": "Frenos, suspensión y ruedas", "kicker": "El contacto con el suelo",
    "intro": "Todo lo que hace el coche —acelerar, frenar, girar— pasa por cuatro huellas de neumático del tamaño de una mano. Frenos y suspensión se encargan de aprovecharlas al máximo.",
    "topics": [
      {"title": "Los frenos", "img": "brakes", "body": [
        "Al pisar el pedal, un circuito hidráulico empuja las pastillas contra un disco que gira con la rueda; el rozamiento convierte la energía del movimiento en calor. En el eje trasero de algunos coches aún se usan frenos de tambor.",
        "El <b>ABS</b> evita que las ruedas se bloqueen en una frenada fuerte, manteniendo la capacidad de girar. El <b>ESP</b> frena ruedas individuales para corregir derrapes, y es obligatorio en la UE desde 2014. Los eléctricos e híbridos añaden la <b>frenada regenerativa</b>, que recupera energía usando el motor como generador.",
      ]},
      {"title": "La suspensión", "img": "macpherson", "body": [
        "La suspensión mantiene las ruedas en contacto con el suelo y aísla a los ocupantes de las irregularidades. Combina un elemento elástico (muelle) con uno amortiguador.",
        "La suspensión <b>McPherson</b>, en la que el amortiguador forma parte del brazo que guía la rueda, es la más extendida en el eje delantero por su sencillez y bajo coste. Otras configuraciones son la de paralelogramo deformable y la multibrazo.",
      ]},
      {"title": "Amortiguadores", "body": [
        "Sin amortiguadores, el coche rebotaría sobre los muelles. El amortiguador frena ese movimiento haciendo pasar aceite por pequeños orificios. Unos amortiguadores gastados alargan la distancia de frenado y reducen la estabilidad.",
        "Muchos coches actuales tienen amortiguación adaptativa, que ajusta su dureza en milisegundos según la carretera y el modo de conducción.",
      ]},
      {"title": "Ruedas y neumáticos", "img": "tire", "body": [
        "El neumático es el único elemento del coche en contacto con la carretera. El dibujo de la banda de rodadura evacúa el agua para evitar el aquaplaning; la profundidad mínima legal es 1,6 mm, aunque se recomienda cambiarlos antes de 3 mm.",
        "En el flanco se indican medidas y características: por ejemplo, <code>205/55 R16 91V</code> significa 205 mm de ancho, altura del 55 % del ancho, estructura radial, llanta de 16 pulgadas, índice de carga 91 (615 kg) y velocidad máxima V (240 km/h).",
      ]},
    ],
  },
  {
    "id": "seguridad", "title": "Seguridad", "kicker": "Activa y pasiva",
    "intro": "La <b>seguridad activa</b> ayuda a evitar el accidente (frenos, neumáticos, ESP, asistentes). La <b>seguridad pasiva</b> reduce sus consecuencias cuando ya es inevitable (estructura, cinturón, airbag, reposacabezas).",
    "topics": [
      {"title": "El cinturón de seguridad", "img": "seatbelt", "body": [
        "El cinturón de tres puntos, patentado por Volvo en 1959 y liberado para que lo usara cualquier fabricante, es el dispositivo que más vidas ha salvado en la historia del automóvil.",
        "Los modernos incluyen <b>pretensores</b>, que lo tensan en milisegundos al detectar el choque, y <b>limitadores de esfuerzo</b>, que ceden ligeramente para no dañar el tórax.",
      ]},
      {"title": "El airbag", "img": "airbag", "body": [
        "Ante un impacto, unos sensores ordenan a un generador de gas inflar una bolsa en unos 30 milisegundos, que amortigua el golpe del ocupante contra el volante, el salpicadero o los laterales.",
        "Es un complemento del cinturón, no un sustituto: sin cinturón el airbag puede incluso causar lesiones. Hoy los coches llevan airbags frontales, laterales, de cortina y de rodilla.",
      ]},
      {"title": "Reposacabezas y estructura", "img": "crashtest", "body": [
        "El reposacabezas, bien ajustado a la altura de la cabeza, evita el «latigazo cervical» en los alcances traseros. La carrocería se diseña con zonas de deformación programada que absorben la energía del choque y una célula rígida que protege a los ocupantes.",
        "Programas como <b>Euro NCAP</b> evalúan desde 1997 la seguridad de los coches nuevos con ensayos de choque y valoran también los asistentes a la conducción.",
      ]},
    ],
  },
  {
    "id": "hoy", "title": "El coche de hoy", "kicker": "Eléctrico, híbrido y conectado",
    "intro": "La mayor transformación del automóvil desde su invención está ocurriendo ahora: la electrificación y la automatización de la conducción.",
    "topics": [
      {"title": "El coche eléctrico", "img": "charging", "body": [
        "Un eléctrico sustituye el motor de combustión por uno o varios motores eléctricos, alimentados por una batería que se recarga en la red. Su rendimiento supera el 85 % frente al 30-40 % de un motor térmico, y no emite gases por el escape.",
        "Se carga en corriente alterna en casa (3-11 kW) o en corriente continua en cargadores rápidos (50-350 kW), que pueden recuperar el 80 % de la batería en 20-30 minutos.",
      ]},
      {"title": "La batería de tracción", "img": "evbattery", "body": [
        "La batería de alta tensión (400 u 800 V) agrupa miles de celdas de iones de litio. Su capacidad se mide en kWh: un utilitario suele llevar entre 40 y 60 kWh, y una berlina entre 70 y 100 kWh, para autonomías de 300 a 600 km.",
        "Un sistema de gestión (BMS) controla la temperatura y la carga de cada celda. Las químicas LFP (litio-ferrofosfato), más baratas y duraderas, conviven con las NMC, de mayor densidad energética.",
      ]},
      {"title": "Los híbridos", "img": "hybrid", "body": [
        "Un híbrido combina motor de combustión y eléctrico. En el <b>híbrido convencional</b> (HEV) la batería se carga sola al frenar y decelerar; el <b>híbrido enchufable</b> (PHEV) tiene una batería mayor que se carga en la red y permite recorrer 50-100 km solo en eléctrico.",
        "Los <b>microhíbridos</b> (MHEV) usan un sistema de 48 V que asiste al motor térmico y recupera energía, con un ahorro más modesto.",
      ]},
      {"title": "Asistentes a la conducción (ADAS)", "img": "lidar", "body": [
        "Cámaras, radares y, en algunos modelos, lídar permiten al coche «ver» su entorno. Desde julio de 2024, la UE exige en todos los coches nuevos frenada de emergencia autónoma, asistente de mantenimiento de carril, aviso de fatiga y adaptación inteligente de velocidad, entre otros.",
        "El lídar mide distancias con pulsos láser y construye una nube de puntos tridimensional del entorno, como la de la imagen.",
      ]},
      {"title": "Conducción autónoma", "img": "waymo", "body": [
        "La SAE define seis niveles de automatización, del 0 (sin asistencia) al 5 (autonomía total). La mayoría de coches actuales se sitúa en el nivel 2: el sistema controla dirección y velocidad, pero el conductor debe vigilar en todo momento.",
        "Algunos servicios de robotaxi ya operan sin conductor (nivel 4) en zonas delimitadas de ciudades como San Francisco, Phoenix o Miami.",
      ]},
    ],
  },
]
