# 05 · Identifica un dispositivo que Linux no reconoce

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-instala-linux-en-una-maquina-virtual.md) · [Siguiente →](06-archivos-y-actualizaciones.md)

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
