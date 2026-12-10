# 20 · PSP con Adrenaline: comprueba primero el menú

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** Consola preparada y espacio libre. No necesitas archivos de juegos para comprobar si abre el entorno PSP.

![Inicio → Menú PSP → Prueba](../assets/20-psp-adrenaline.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** El menú de PSP puede funcionar aunque un juego específico no arranque.

**¿Para qué?** Distinguir instalación inicial, ruta del juego y problema del archivo.

**¿Cómo?** Inicializa Adrenaline, confirma el XMB y después prueba un archivo autorizado.

**¿Cuándo usarlo?** Al agregar PSP o si Adrenaline vuelve a solicitar los datos del sistema PSP.

## En la práctica

1. Instala el VPK de [Adrenaline](https://github.com/TheOfficialFloW/Adrenaline) en tu entorno ya preparado. Abre la aplicación y sigue el mensaje de instalación de su componente PSP 6.61. Si pide `661.PBP`, es un archivo del sistema PSP; no es un VPK ni una actualización del firmware de Vita. Usa solo el método y origen autorizados que documente el proyecto para tu versión, sin descargar copias de sitios desconocidos.
2. Reinicia la aplicación cuando lo solicite. Busca el **XMB**, el menú horizontal de PSP. Si no llegas a verlo, no copies más juegos todavía.
3. En la instalación del proyecto, las imágenes PSP autorizadas con extensión `.iso` o `.cso` se ubicaron en `ux0:pspemu/ISO/`. Revisa el almacenamiento PSP seleccionado por Adrenaline si no aparece el archivo. Prueba un título; sal por el menú disponible en tu versión y vuelve a abrirlo.
4. Si falla solo un juego, no reinstales la aplicación sin antes contrastar con otro archivo de prueba. Si falla antes del XMB, revisa el diagnóstico del arranque inicial.

**Observado:** entorno PSP iniciado y juegos probados. **Qué debe verse:** menú y, aparte, arranque real de un juego. Registra ambos.

[← Capítulo 19](19-nintendo-64-daedalusx64.md) · [Capítulo 21 →](21-ps1-eboot.md)
