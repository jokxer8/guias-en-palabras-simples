# 01 · ¿Qué es Linux y dónde lo usas?

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-elige-y-prueba-linux.md)

## Antes del ejemplo: recuerda y prepara

Piensa en la última vez que guardaste una nota. ¿Qué parte viste en pantalla y qué parte crees que hizo posible guardar el archivo? No necesitas conocer términos técnicos para comenzar.

Predice qué capa atendería un teclado y cuál mostraría una ventana.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No requiere instalación. Una foto del escritorio no identifica por sí sola el núcleo ni la distribución.

## De qué trata este capítulo

Cuando guardas una nota ves el editor, no todo lo que ocurre por debajo. Este capítulo separa esas capas: el **núcleo** coordina el equipo; una **distribución** lo reúne con las herramientas que hacen utilizable el sistema; el **escritorio** es la parte gráfica con la que interactúas. No hace falta abrir una terminal: vas a reconocer qué papel cumple cada pieza en una situación conocida.

**Antes de empezar:** No necesitas Linux, una cuenta ni instalar nada.

**Meta:** distinguir el núcleo, la distribución y el escritorio. **Tiempo:** 8 minutos. No necesitas instalar nada.

## 1. El núcleo hace de puente con el equipo

- **¿Por qué?** Un programa no tiene que saber cómo funciona cada teclado o cada disco.
- **¿Para qué?** El núcleo (o *kernel*) coordina recursos como la memoria, el procesador y los dispositivos para que los programas puedan trabajar.
- **¿Cómo?** Imagina que guardas una nota. Tú usas el editor; el sistema pide que se guarde y el núcleo coordina la escritura en el almacenamiento mediante el controlador. Mira qué parte ves y cuál trabaja debajo.
- **¿Cuándo usarlo?** Cuando alguien diga «Linux». En sentido estricto habla del núcleo; en una conversación puede referirse a todo el sistema.

![Esquema de una nota guardada: editor, núcleo y almacenamiento.](../assets/01-capas.svg)

## 2. El mismo tipo de núcleo, sistemas diferentes

- **¿Por qué?** Una laptop de oficina, un servidor y un teléfono no necesitan las mismas aplicaciones.
- **¿Para qué?** Una **distribución** reúne el núcleo con herramientas, paquetes, instalación y actualizaciones. El **escritorio** es la parte visual: ventanas, menús y paneles. Una distribución puede ofrecer varios escritorios o funcionar sin uno.
- **¿Cómo?** Compara la tabla. Busca qué problema resuelve cada sistema y no te guíes solo por su aspecto.
- **¿Cuándo usarlo?** Cuando quieras escoger un sistema, seguir un tutorial o averiguar si un programa es compatible.

![Maqueta didáctica: el menú pertenece al escritorio; la información del sistema distingue la distribución y el núcleo.](../assets/01-pantalla.svg)

| Sistema o familia | Cómo se relaciona con Linux | Primer uso razonable |
|---|---|---|
| **Debian GNU/Linux** | Distribución comunitaria que reúne el núcleo Linux y herramientas del sistema. | Aprender administración o montar un servidor de práctica. También tiene escritorio. |
| **Ubuntu Desktop** | Distribución basada en Debian, con instalador y entorno de escritorio. | Probar un escritorio de uso general. |
| **AnduinOS** | Distribución basada en Ubuntu, con una interfaz pensada para una transición familiar. | Comparar su experiencia de escritorio con Ubuntu. |
| **Kali Linux** | Distribución basada en Debian orientada a auditoría de seguridad autorizada. | Conocer para qué existe; no es la recomendación para un primer escritorio. |
| **Android** | Sistema para móviles con un núcleo basado en Linux y su propia plataforma de aplicaciones. | Reconocer Linux en el teléfono. No des por hecho que ejecuta programas de Ubuntu. |

**Práctica sin instalar.** Imagina que alguien usa un teléfono Android y otra persona una laptop con Ubuntu. ¿Qué tienen en común? ¿Por qué no basta ese dato para saber si pueden ejecutar la misma aplicación?

<details><summary>Comprueba después de responder</summary>

Ambos se apoyan en un núcleo de la familia Linux; el entorno de aplicaciones es distinto.

</details>

[Debian: qué es](https://www.debian.org/intro/about) · [Ubuntu Desktop](https://ubuntu.com/desktop) · [AnduinOS: documentación](https://docs.anduinos.com/) · [Kali: qué es](https://www.kali.org/docs/introduction/what-is-kali-linux/) · [Kali: a quién se dirige](https://www.kali.org/docs/introduction/should-i-use-kali-linux/) · [AOSP: núcleo de Android](https://source.android.com/docs/core/architecture/kernel)

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Imagina una biblioteca que guarda una nota. Compara Ubuntu Desktop y Debian de escritorio; una laptop usa otro escritorio sin cambiar la distribución. No hace falta VM.

Resuelve estas tres actividades en papel o en una nota. No necesitas instalar Linux ni usar una máquina virtual. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica editor, núcleo y Ubuntu en un esquema de tres capas. | Esquema con tres elementos etiquetados y una flecha que represente la solicitud de guardar la nota. |
| Intermedia · transfiere | Compara dos distribuciones para un equipo con uso de notas: separa qué cambia y qué se conserva. | Tabla de dos distribuciones con una necesidad común, una diferencia comprobada y la fuente de cada descripción. |
| Difícil · decide | Explica a otra persona por qué cambiar el escritorio no equivale a cambiar todo Linux. | Explicación oral o escrita de 3–4 frases que distinga cambios de interfaz, distribución y núcleo sin atribuir a uno las funciones de otro. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-01) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-01).

**Recuperación activa:**

- **24 horas:** En una tablet ves una aplicación de notas y un menú distinto. Escribe qué puede observarse y qué datos serían necesarios para afirmar que cambió el núcleo.
- **7 días (repaso individual):** A utiliza Debian con escritorio ligero; B utiliza Ubuntu Desktop. Ambas fichas registran núcleo Linux versión X y aplicación «Notas». Dibuja tres capas para cada una y anota qué dato compartido no garantiza que las aplicaciones sean intercambiables.
- **30 días (repaso individual):** Un teléfono Android y una laptop Ubuntu dicen «Linux» en su ficha; alguien afirma que pueden instalar exactamente las mismas aplicaciones. Escribe un argumento de tres frases e indica qué dato faltaría para comprobar compatibilidad. No instales nada.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-01).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](02-elige-y-prueba-linux.md).
