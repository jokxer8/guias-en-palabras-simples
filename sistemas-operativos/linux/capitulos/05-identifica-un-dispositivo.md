# 05 · Identifica un dispositivo que Linux no reconoce

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-instala-linux-en-una-maquina-virtual.md) · [Siguiente →](06-archivos-y-actualizaciones.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **anfitrión y adaptación de red** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`lspci` enumera dispositivos PCI y `lsusb` los USB; que se enumeren no acredita su funcionamiento.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No instales controladores ni pruebes dispositivos físicos sin entorno autorizado.

## Antes de seguir

Piensa en dos preguntas: «Linux ve esta pieza» y «puedo usar esta pieza». El **controlador** ayuda al sistema a comunicarse con ella; el **firmware** es código que puede necesitar la propia pieza. Primero mirarás lo que ve Ubuntu. Si ves Ethernet en la ventana de la VM, eso todavía no responde si el Wi-Fi físico funciona.

**Antes de empezar:** Usa la VM para el adaptador virtual. Para el Wi-Fi físico, necesitas una sesión de prueba opcional del 02, preparada con 03. Consulta: [02](02-elige-y-prueba-linux.md), [04](04-instala-linux-en-una-maquina-virtual.md).

**Meta:** Distinguir lo que detecta Ubuntu de lo que el dispositivo consigue hacer. Usa la VM del capítulo 04; la prueba física es opcional. **Tiempo estimado:** 12 minutos.

## 1. Distingue la red virtual del Wi-Fi físico

**¿Por qué?** La máquina virtual recibe el hardware que simula el programa de virtualización, no todos los componentes del anfitrión.

**¿Para qué?** Para no confundir Ethernet virtual con el controlador de la tarjeta Wi-Fi física.

**¿Cómo?** Dentro de Ubuntu en la VM, abre **Configuración → Red**. Si Ubuntu muestra una conexión cableada pero tu computadora usa Wi-Fi, no hay contradicción: el invitado puede usar un adaptador Ethernet virtual y el anfitrión conectarse por Wi-Fi. Si quieres probar el adaptador físico, hazlo solo desde la [sesión de prueba del capítulo 02](02-elige-y-prueba-linux.md#2-haz-una-prueba-desde-un-usb-sin-abrir-el-instalador) en el propio equipo, sin instalar Ubuntu ni conectar discos físicos a la VM.

**¿Cuándo usarlo?** Antes de sacar conclusiones sobre compatibilidad de Wi-Fi o decidir si necesitas un controlador.

![Maqueta: Equipo anfitrión; Wi-Fi físico; Se conecta a tu red; Ubuntu en VirtualBox; Ethernet virtual; No prueba el Wi-Fi físico.](../assets/05-1-identifica-un-dispositivo.svg)

## 2. Identifica el dispositivo sin instalar nada

**¿Por qué?** El nombre comercial no siempre coincide con el chip que usa Linux. Detectar el chip tampoco demuestra que funcione.

**¿Para qué?** Para registrar qué ve el sistema antes de decidir el siguiente paso.

**¿Cómo?** Abre la terminal. Ejecuta `lspci -nnk` si buscas un dispositivo PCI, como una tarjeta de red interna; fíjate en el nombre, el par de identificadores y `Kernel driver in use` si aparece. Ejecuta `lsusb` si buscas un periférico USB: muestra el identificador del fabricante y producto, no confirma un controlador en uso. En la VM no conectes un USB físico solo para esta práctica. Ambos comandos consultan información; no necesitan `sudo`. Si falta el comando o el dispositivo no aparece, anótalo sin instalar nada. El controlador es el software que comunica Linux con el dispositivo; el firmware es código que usa el propio dispositivo. Si el dispositivo aparece, pero no funciona, no des por hecho cuál falta.

**¿Cuándo usarlo?** Cuando un adaptador, sonido o vídeo falla y necesitas saber qué dispositivo buscar en la documentación de tu edición.

![Maqueta: lspci -nnk; PCI: ID y controlador; Mira Kernel driver in use; lsusb; USB: ID del dispositivo; Detectado no implica funcional.](../assets/05-2-identifica-un-dispositivo.svg)

**Aplica la idea:** alguien anota «Ethernet aparece en mi VM, así que mi Wi-Fi físico funciona». Reescribe la nota separando qué vio, de qué equipo habla y qué queda sin probar.

**Comprueba:** Anota el entorno, el dispositivo, si se detecta y si funciona. Ejemplo: «VM: Ethernet virtual detectada; Wi-Fi físico no probado». Si encontraste un ID, apunta solo ese dato y evita incluir direcciones de red o números de serie.

[Ubuntu: comprobar el hardware inalámbrico](https://help.ubuntu.com/stable/ubuntu-help/net-wireless-troubleshooting-hardware-check.html.en) · [Manual de lspci](https://manpages.debian.org/trixie/pciutils/lspci.8.en.html) · [Manual de lsusb](https://manpages.debian.org/bookworm/usbutils/lsusb.8.en.html)

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Anfitrión usa Wi-Fi; invitado lista Ethernet virtual. Ficha A adaptador enumerado, sin prueba; ficha B adaptador enumerado y archivo ficticio de prueba recibido. Impresora del anfitrión no aparece en inventario del invitado.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una VM con Ethernet virtual y anfitrión Wi-Fi, anota dos observaciones sin inferir conexión física. | Dos observaciones independientes: origen del adaptador y red usada por cada equipo. |
| Intermedia · transfiere | Compara dos fichas: un adaptador enumerado sin prueba y otro funcional; marca evidencias diferentes. | Tabla que distingue detección de funcionamiento y escribe una evidencia necesaria en cada ficha. |
| Difícil · decide | Elabora una nota de diagnóstico para un periférico sin detectar, con siguiente consulta no invasiva. | Nota con dispositivo, entorno físico/virtual, síntoma, consulta de lectura y límite de lo observado, sin instalación. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-05) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-05).

**Recuperación activa:**

- **24 horas:** Un USB aparece en anfitrión pero no en invitado. Explica qué observación falta antes de afirmar que el dispositivo está dañado.
- **7 días (repaso individual):** Inventario ficticio: anfitrión Wi-Fi conectado; invitado tiene Ethernet virtual PCI detectado y red disponible; impresora USB enumera fabricante/producto solo en anfitrión. Redacta ficha de entorno, detección y funcionamiento, diferenciando lo que falta.
- **30 días (repaso individual):** Ficha PCI muestra nombre de tarjeta y Kernel driver in use; la USB solo identificadores. No hay pruebas funcionales. Alguien propone instalar firmware por aparecer ambas en lista. Qué demuestra cada ficha y qué consulta autorizada y no invasiva harías después?

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-05).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](06-archivos-y-actualizaciones.md).
