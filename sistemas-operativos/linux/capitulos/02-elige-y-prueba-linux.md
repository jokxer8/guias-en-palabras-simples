# 02 · Elige y prueba Linux sin instalarlo

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-que-es-linux.md) · [Siguiente →](03-descarga-y-verifica-la-iso.md)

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
