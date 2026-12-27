# 02 · Elige y prueba Linux sin instalarlo

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-que-es-linux.md) · [Siguiente →](03-descarga-y-verifica-la-iso.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **distribución y escritorio** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

RAM es memoria de trabajo, no espacio del disco; una VM usa parte de los recursos del equipo anfitrión.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Nada de grabar USB sin identificar su contenido y haber completado el capítulo 03.

**Antes de empezar:** Completa primero la ficha de tu equipo. Para probar con USB, pasa al 03 y vuelve con la ISO verificada. Consulta: [01](01-que-es-linux.md).

**Meta:** elegir una primera distribución con criterio y preparar una prueba que no cambie tu sistema habitual. **Tiempo:** 10 minutos de lectura; la prueba es opcional.

## Antes de empezar

Probar Linux no te obliga a reemplazar tu sistema. Primero compararás una **distribución** con lo que necesitas hacer en tu equipo. La práctica opcional te permite probar en una **máquina virtual** (otra computadora simulada dentro de la tuya) o desde un **USB de arranque** sin instalar el sistema en tu disco. El USB sí requiere preparación; si no tienes una memoria de prueba, haz la comparación en papel o en una máquina virtual.

## 1. Elige por lo que necesitas, no por el nombre

- **¿Por qué?** Un escritorio ligero puede dejar más memoria para tus aplicaciones. El navegador, el video y las herramientas pesadas siguen necesitando recursos.
- **¿Para qué?** Para saber si puedes aprovechar un equipo sin comprar nada ni perder acceso a un programa imprescindible.
- **¿Cómo?** Anota RAM, tipo de procesador (por ejemplo x86-64 o ARM) y espacio libre. Después escribe tus tres tareas habituales y el modelo de un dispositivo imprescindible. Compara los requisitos de la edición oficial y comprueba si tus aplicaciones tienen versión Linux, una alternativa web o un reemplazo que de verdad te sirva.
- **¿Cuándo usarlo?** Antes de descargar una imagen o decidir si vale la pena cambiar de sistema.

![Ficha de ejemplo: memoria, procesador, programas imprescindibles y dispositivos.](../assets/02-ficha.svg)

| Situación | Qué probar | Qué puede frenarte |
|---|---|---|
| Quieres un escritorio general en un equipo que cumple los requisitos | Ubuntu Desktop en una edición con soporte. | Una aplicación de trabajo, impresora o juego concreto puede no ser compatible. |
| Te falta memoria para un escritorio más pesado | Compara Xubuntu, que usa Xfce, con los requisitos de tu equipo. | Un escritorio ligero no acelera por sí solo las videollamadas ni muchas pestañas abiertas. |
| Dependencia de un programa que solo tienes en tu sistema actual | Consérvalo y prueba Linux como invitado en una máquina virtual, si tu equipo tiene margen, o deja la decisión para después. | Una VM usa recursos del equipo y no confirma si funcionará el Wi-Fi físico. |

No elijas una edición sin mantenimiento solo porque pide menos recursos. Verifica el soporte y los requisitos de **esa** edición antes de descargar.

**Siguiente paso de la ruta:** con tu ficha completa, [elige y verifica la ISO en el capítulo 03](03-descarga-y-verifica-la-iso.md). Vuelve a la sección 2 solo si vas a probar desde USB.

## 2. Haz una prueba desde un USB, sin abrir el instalador

- **¿Por qué?** Ver que arranca no es lo mismo que ver que funciona el sonido o el Wi-Fi.
- **¿Para qué?** Una sesión de prueba desde USB permite comprobar periféricos reales antes de considerar una instalación.
- **¿Cómo?** Antes de crear el USB, sigue el [capítulo 03](03-descarga-y-verifica-la-iso.md) y vuelve solo si la firma y la huella coinciden. Si ya tienes un USB cuyo contenido puedes borrar, respáldalo y sigue la [guía oficial de creación del USB](https://documentation.ubuntu.com/desktop/en/latest/how-to/create-a-bootable-usb-stick/) desde tu sistema actual. **Crear el USB borra su contenido:** confirma modelo y capacidad antes de escribirlo. Arranca desde el menú temporal del equipo y elige **Try Ubuntu / Probar Ubuntu** cuando aparezca la opción. No abras el instalador, no montes discos internos y no toques particiones. Al terminar, apaga, retira el USB y vuelve a iniciar normalmente. Si no tienes un USB adecuado, completa solo la ficha del primer tema.
- **¿Cuándo usarlo?** Cuando ya elegiste una opción y quieres probar pantalla, teclado, Wi-Fi, sonido o un periférico antes de comprometerte. No cambies Secure Boot ni ajustes de almacenamiento para forzar esta primera prueba.

![Maqueta de la pantalla inicial: selecciona Probar Ubuntu; instalar queda fuera de esta práctica.](../assets/02-probar.svg)

**Práctica.** Completa esta ficha: `Wi-Fi: funciona / falla / no probado · sonido: … · teclado: … · dispositivo imprescindible: …`. Un equipo puede verse más lento por arrancar desde USB. Si algo falla, anota el modelo y la edición que probaste. Un controlador ayuda al sistema a comunicarse con la pieza; el firmware es software que puede necesitar el propio dispositivo para funcionar. No descargues un «paquete universal» de controladores: primero se identifica la pieza y se distingue entre controlador, firmware y configuración.

**Comprueba:** sabes cuál fue tu resultado para cada dispositivo y puedes justificar si sigues, cambias de opción o conservas tu sistema.

[Ubuntu: prueba desde USB](https://ubuntu.com/desktop/docs/en/latest/tutorial/try-ubuntu-desktop/) · [Xubuntu: requisitos](https://xubuntu.org/download/)

**Referencia documental:** los enlaces de consulta anteriores remiten a documentación de los proyectos o manuales técnicos; revisa la edición de tu VM.

## Comprueba tu autonomía

**Datos para las actividades:** Equipo ficticio x86-64, 4 GB RAM y 40 GB libres, escribe notas y necesita impresora. Fichas A escritorio: requiere 3 GB/20 GB; B escritorio: 6 GB/25 GB; datos simulados, no requisitos de versiones reales. Programa imprescindible solo disponible en sistema actual.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una ficha ficticia de 4 GB RAM y 40 GB libres, lista dos necesidades y una limitación. | Ficha que separa memoria RAM, almacenamiento y dos tareas concretas de usuario. |
| Intermedia · transfiere | Compara primero las dos ediciones ficticias y predice cuál cumple los recursos. Si puedes, contrástalas luego con dos ediciones reales consultando documentación oficial. | Dos filas de RAM/disco comparadas con los datos de la maqueta; si consultas ediciones reales, incluye fecha, arquitectura, fuente y aplicación imprescindible. |
| Difícil · decide | Un equipo necesita un programa exclusivo de otro sistema: decide entre VM, USB de prueba o no migrar, justificando el riesgo. | Decisión entre VM, USB opcional o mantener sistema vigente, con justificación de compatibilidad y condición para posponer. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-02) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-02).

**Recuperación activa:**

- **24 horas:** Equipo ficticio con 8 GB RAM, 12 GB libres y requisito A de 4/20: identifica qué umbral falla y qué dato de la impresora falta.
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#recuperación-01); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-01); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 01. Intenta [la evaluación acumulativa del módulo 01](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-01) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](03-descarga-y-verifica-la-iso.md).
