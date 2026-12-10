# 13 · Prepara las carpetas e instala un VPK propio

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Consola ya preparada, montaje comprobado, administrador de archivos disponible y una copia fuera de la tarjeta. Si faltan iconos, lee antes el [diagnóstico](10-solucion-de-problemas.md).

![Carpeta → Instalador → Aplicación](../assets/13-apps-y-carpetas.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Tener un instalador copiado no significa que exista una aplicación instalada.

**¿Para qué?** Reducir extracciones de la microSD y saber qué archivo corresponde a cada herramienta.

**¿Cómo?** Organiza los instaladores por función e instala uno a la vez mediante el gestor disponible.

**¿Cuándo usarlo?** Cuando ya confirmaste qué dispositivo está montado en ux0:.

## En la práctica

1. Antes de sacar la microSD, apaga por completo. Si Windows no puede leer el volumen, cancela el formato y usa solo una [ruta de transferencia compatible](08-transferencia-ftp.md). Un cable de carga no garantiza transferencia; el lector solo sirve con un volumen que Windows puede leer.
2. Separa instaladores VPK, paquetes de datos y tus archivos de práctica. Guarda nombre, versión, autor y origen de cada aplicación. No borres la original para «hacer espacio» en este punto.
3. En la Vita preparada, abre **VitaShell** o un administrador de archivos que ya funcione. Comprueba `ux0:` y navega a tu carpeta `vpk`. Selecciona e instala solo el VPK de una herramienta de confianza y vuelve a LiveArea para abrirla. Si una aplicación solicita permisos elevados y no entiendes por qué, cancela.
4. Si VitaShell o VitaDeploy no aparecen al cambiar la tarjeta, antes de instalar nada vuelve a la original con la consola apagada. Si reaparecen, has aislado un problema de contenido o montaje de la nueva. Si no dispones de ningún gestor funcional, no borres ni reinstales el sistema como primera reacción.

~~~text
ux0:vpk/
├── 01-Base/
├── 02-Emuladores/
├── 03-Opcionales/
└── 04-Dependencias/
~~~

**Ejemplo:** poner un VPK legítimo en `01-Base` y verificar que primero se ve como archivo y, después de instalarlo, como una aplicación diferente en LiveArea. En la experiencia del proyecto se volvió a disponer de VitaDeploy y VitaShell; ese resultado no justifica repetir una modificación de firmware cada vez que falte una burbuja.

**Comprueba:** abre solo la aplicación recién instalada. Si no aparece, revisa la ruta y el mensaje de instalación antes de mover otros archivos. Fuentes: [VitaShell](https://github.com/TheOfficialFloW/VitaShell), [VitaDeploy](https://github.com/SKGleba/VitaDeploy).

[← Capítulo 12](12-antes-de-cambiar-la-consola.md) · [Capítulo 14 →](14-retroarch-primera-prueba.md)
