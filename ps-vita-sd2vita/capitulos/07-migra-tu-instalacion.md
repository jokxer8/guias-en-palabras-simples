# 07 · Migra aplicaciones y partidas sin tocar la original

[← Catálogo](../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

![Tarjeta original → Copia verificada → Tarjeta nueva](../assets/07-migra-tu-instalacion.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Una copia incompleta puede dejar fuera partidas y datos invisibles en Windows.
- **¿Para qué?** Copiar la raíz completa y verificarla antes del primer arranque.
- **¿Cómo?** Compara origen, respaldo y destino, incluidos los archivos ocultos.
- **¿Cuándo usarlo?** Cuando la original todavía funciona y quieres mantener la instalación.

## Copia antes de cambiar

1. Apaga completamente la Vita; no la dejes en reposo. Retira la microSD original y colócala en el lector. Si Windows pide formatearla, **cancela**. En ese caso prueba la copia por FTP con la original otra vez en la consola.
2. En el Explorador de Windows, activa **Elementos ocultos**. En **Opciones del Explorador → Ver**, desmarca temporalmente **Ocultar archivos protegidos del sistema operativo**. No muevas ni borres datos de la original.
3. Copia el **contenido de la raíz** a una carpeta local nueva. Comprueba que no haya errores y revisa las carpetas esperadas. `app` contiene datos de aplicaciones, `appmeta` metadatos, `license` licencias, `data` datos de aplicaciones y `user` datos de usuario, incluidas partidas según el juego. No todos los equipos tienen todos esos directorios. `System Volume Information` lo gestiona Windows y no es un dato de Vita que debas migrar.
4. Comprueba el respaldo comparando recuento, tamaños y, si puedes, huellas SHA-256 de los archivos seleccionados en origen y destino. Abre algunos archivos que puedas leer. Si hay diferencias, anótalas y resuélvelas antes de seguir.
5. Expulsa la original y guárdala intacta. Prepara la nueva según el capítulo 05. Copia lo que hay **dentro del respaldo** a la raíz del nuevo volumen: debe verse `app` directamente en la unidad si estaba en el origen, no dentro de una carpeta «Respaldo».
6. Repite la comparación, expulsa la nueva de forma segura y colócala con la Vita apagada. Enciéndela y pasa a las verificaciones del capítulo 09. Vuelve a ocultar los archivos protegidos en Windows.

Una carpeta llena de instaladores VPK no equivale a una copia completa de lo que había en `ux0:`. Conserva los archivos propios y las licencias sin alterar; copiar archivos no reinstala el firmware.

## Comprueba que lo entendiste

Compara origen, respaldo y destino, incluidos los archivos ocultos. Si algo no coincide, anota el punto exacto antes de pasar al siguiente paso.

[← Anterior: 06](06-google-drive-y-win32-disk-imager.md) · [Siguiente: 08 →](08-transferencia-ftp.md)
