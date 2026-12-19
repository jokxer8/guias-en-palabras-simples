# 26 · Verificación final, matriz de errores y glosario

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Imagina una foto de una biblioteca llena: prueba que se ven portadas, pero no que puedes abrir lo que aparece allí. Una **bitácora** es una nota que deja juntos el síntoma, la única comprobación realizada y su resultado. Vas a usarla para separar hechos observados de pruebas pendientes, sin convertir una captura en una garantía.

**Antes de empezar:** Ten a mano el modelo, el plan de almacenamiento y una muestra autorizada por plataforma. No hace falta que tengas todos los sistemas de la guía.

![Síntoma → Una comprobación → Evidencia](../assets/26-verifica-y-manten.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Un diagnóstico claro evita repetir un formato o una instalación que ya funcionaba.

**¿Para qué?** Mantener una bitácora que separe lo observado de lo pendiente.

**¿Cómo?** Anota el síntoma, cambia una sola variable y verifica el resultado.

**¿Cuándo usarlo?** Al cerrar la configuración y cada vez que agregues una plataforma o cambies de microSD.

## En la práctica

| Problema | Causa posible | Diagnóstico / próxima acción | Riesgo |
|---|---|---|---|
| Disk Imager no abre | Conflicto con unidad virtual | [Cierra Drive y vuelve a abrir, sin escribir](06-google-drive-y-win32-disk-imager.md). | Bajo |
| Error 21 durante Read | Lector inestable o error de lectura | [Aísla el lector y descarta la imagen parcial](25-imagen-y-respaldo-nas.md). | No usar el respaldo parcial |
| MicroSD no aparece o Windows pide formato | Montaje o sistema de archivos no reconocido | Cancela y [confirma YAMT/TexFAT frente a StorageMgr/exFAT](05-prepara-microsd-en-windows.md). MBR y GPT son esquemas de particiones, no sistemas de archivos. | Formatear borra el medio |
| Faltan VitaDeploy/VitaShell; VPK no aparece | Otro montaje, tarjeta vacía o carpeta incorrecta | [Arranca con la original y verifica ux0 y archivo](13-apps-y-carpetas.md). | No reinstalar a ciegas |
| RetroArch abre sin recursos o sin núcleos | Datos mal ubicados o versión incorrecta | [Comprueba que no anidaste el directorio](14-retroarch-primera-prueba.md). | No borrar configuraciones |
| DaedalusX64 pide libshacccg | Dependencia gráfica ausente | [Verifica versión y dependencia](19-nintendo-64-daedalusx64.md). | No sustituir archivos del sistema al azar |
| Adrenaline solicita 661.PBP; PSP/PS1 muestra daño | Sistema PSP no inicializado o archivo/ruta inválido | [Comprueba XMB](20-psp-adrenaline.md) antes de [revisar EBOOT](21-ps1-eboot.md). | Evita borrar juegos funcionales |
| PKGj vacío | Catálogo sin cargar o red | [Separa red y derechos de uso](22-paquetes-licencias.md). | No añade permisos |
| RetroFlow no detecta juegos o falta arte | Directorio o coincidencia de nombre | [Prueba el emulador directamente y revisa una categoría](24-retroflow-biblioteca.md). | Evita duplicar o mover todo |
| FBNeo reconoce el título pero faltan archivos | ROMset, conjunto principal o BIOS incompatibles | [Compara con DAT de esa versión](23-neo-geo-finalburn-neo.md). | No reconstruir el original |
| Juego abre y va lento | Compatibilidad por título o ajustes | Vuelve a valores conocidos; prueba una opción a la vez y registra el efecto. | No convertir una muestra en garantía |

**Lista final:** arranque; versión y estado anotados; capacidad y montaje; VitaDeploy/VitaShell si se usan; una prueba RetroArch por núcleo; menú PSP y una prueba PSP/PS1 si corresponde; DaedalusX64 y VitaDB si se usan; biblioteca, arte y favoritos; una partida guardada que vuelve a abrir; imagen, SHA-256 y restauración en medio aparte cuando se hagan. Marca cada fila como **observada**, **solo documentada**, **no aplicable** o **pendiente**, con fecha.

**Glosario abreviado:** firmware = software del dispositivo; VPK = instalador; `ux0:` = almacenamiento principal montado; `uma0:` = montaje secundario cuando se asigna; `ur0:` = almacenamiento interno del sistema, distinto de `imc0:` cuando se usa como volumen interno de usuario; núcleo = motor de una plataforma; estado = copia instantánea del emulador; BIOS = datos base de una máquina; DAT = lista de elementos esperados; SHA-256 = huella de un archivo para comparar copias. [FAQ de almacenamiento](11-preguntas-frecuentes.md).

**Cierre:** anota un éxito y un pendiente con evidencia. Una captura de portada muestra que RetroFlow detectó un título; para afirmar que lo ejecutó necesitas una prueba distinta. La copia maestra y su restauración se mantienen como pendientes del caso.

### Práctica de lectura

Registra este caso ficticio: la herramienta abrió, la copia se interrumpió y la tarjeta original sigue intacta. Anota un hecho verificado, una comprobación pendiente y la decisión de no usar el respaldo incompleto. No hace falta repetir la operación para resolver el ejercicio.

[← Capítulo 25](25-imagen-y-respaldo-nas.md) · [Volver al índice →](../README.md)
