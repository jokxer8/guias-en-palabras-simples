# 07 · Migra aplicaciones y partidas sin tocar la original

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Si guardas una fotocopia de un documento, no necesitas entregar ni romper el original. Aquí se aplica la misma idea: **origen** es donde está el contenido que funciona, **respaldo** es la copia independiente y **destino** es donde terminaría la migración. Ver un archivo en el respaldo no confirma que ya llegó al destino. Primero comprueba la copia fuera de ambas tarjetas.

**Antes de empezar:** Para la sección 1 basta la original funcional; para la sección 2 necesitas la nueva preparada en el 05 y un destino reconocible. Consulta: [04](04-almacenamiento.md).

![Tarjeta original → Copia verificada → Tarjeta nueva](../assets/07-migra-tu-instalacion.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Una copia incompleta puede dejar fuera partidas y datos invisibles en Windows.
- **¿Para qué?** Copiar la raíz completa y verificarla antes del primer arranque.
- **¿Cómo?** Compara origen, respaldo y destino, incluidos los archivos ocultos.
- **¿Cuándo usarlo?** Cuando la original todavía funciona y quieres mantener la instalación.

## 1. Haz el respaldo antes de cambiar

1. Apaga completamente la Vita; no la dejes en reposo. Retira la microSD original y colócala en el lector. Si Windows pide formatearla, **cancela**. En ese caso, vuelve a colocar la original con la Vita apagada y usa la [copia al PC por FTP](08-transferencia-ftp.md#1-de-la-vita-al-pc-haz-el-respaldo). Los pasos 2 y 3 son para el lector de Windows; el paso 4 aplica a ambos métodos.
2. En el Explorador de Windows, activa **Elementos ocultos**. En **Opciones del Explorador → Ver**, desmarca temporalmente **Ocultar archivos protegidos del sistema operativo**. No muevas ni borres datos de la original.
3. Copia el **contenido de la raíz** a una carpeta local nueva. Comprueba que no haya errores y revisa las carpetas esperadas. `app` contiene datos de aplicaciones, `appmeta` metadatos, `license` licencias, `data` datos de aplicaciones y `user` datos de usuario, incluidas partidas según el juego. No todos los equipos tienen todos esos directorios. `System Volume Information` lo gestiona Windows y no es un dato de Vita que debas migrar.
4. Comprueba el respaldo comparando recuento, tamaños y, si puedes, huellas SHA-256 de los archivos seleccionados en origen y destino. Abre algunos archivos que puedas leer. Si hay diferencias, anótalas y resuélvelas antes de seguir.
**Punto de paso:** cuando el respaldo esté verificado, [prepara solo la tarjeta nueva](05-prepara-microsd-en-windows.md). Luego vuelve a la sección 2 de este capítulo para copiar.

## 2. Elige la ruta para copiar a la nueva

Guarda la original intacta y prepara solo la nueva según el [capítulo 05](05-prepara-microsd-en-windows.md).

| Situación | Qué hacer |
|---|---|
| Windows abre la nueva y confirmas que es la unidad correcta | Copia **el contenido** del respaldo a la raíz del volumen; si en el origen había una carpeta `app`, debe quedar directamente en la unidad, no dentro de «Respaldo». Compara los archivos, expulsa la nueva y colócala con la Vita apagada. |
| Windows no lee la nueva, pero la Vita sí la monta | Cancela el aviso de formato de Windows. Sigue la [copia del PC a la Vita](08-transferencia-ftp.md#2-del-pc-a-la-vita-confirma-el-destino-antes-de-escribir) solo si puedes abrir VitaShell sin la tarjeta original y comprobar qué unidad es la nueva. |
| Ambas microSD usan el mismo adaptador y no puedes acceder a la nueva sin depender de la original | **Detente en el respaldo verificado.** Guarda la original intacta. No cambies tarjetas con la consola encendida ni escribas en una unidad elegida por su nombre. |

La [transferencia documentada para la instalación inicial de YAMT](https://vita.hacks.guide/yamt.html#section-iii---transferring-data) parte de una **memoria Sony o un almacenamiento interno** como origen. En ese ejemplo, la nueva SD2Vita se monta temporalmente en `uma0:`. No significa que `uma0:` sea siempre el destino ni que dos microSD con un solo adaptador estén disponibles al mismo tiempo.

Cuando hayas comprobado la copia en la nueva, pasa al [capítulo 09](09-validacion-final.md). Si cambiaste la vista del Explorador, vuelve a ocultar los archivos protegidos.

Una carpeta llena de instaladores VPK no equivale a una copia completa de lo que había en `ux0:`. Conserva los archivos propios y las licencias sin alterar; copiar archivos no reinstala el firmware.

## Comprueba que lo entendiste

Haz el recorrido en papel con un archivo propio de prueba: tarjeta original → carpeta del respaldo → tarjeta nueva. Si lo abres desde el respaldo pero aún no puedes comprobar cuál es la unidad nueva, ¿qué pudiste demostrar? Escribe dónde pararías y por qué no darías la migración como terminada.

[← Anterior: 06](06-google-drive-y-win32-disk-imager.md) · [Siguiente: 08 →](08-transferencia-ftp.md)
