# 03 · Descarga y verifica tu ISO antes de usarla

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](02-elige-y-prueba-linux.md) · [Siguiente →](04-instala-linux-en-una-maquina-virtual.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **arquitectura y elección de edición** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una huella SHA-256 es un resumen de los bytes; la firma se comprueba con la clave oficial, no basta comparar dos archivos de una misma fuente desconocida.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Comprobar nombre completo, firma y huella; no confundir la integridad con autenticidad.

## Antes de seguir

Piensa en la ISO como un disco de instalación guardado en un archivo. Antes de arrancarlo necesitas contestar dos preguntas distintas: de quién viene la lista de huellas y si tu archivo coincide con la huella de esa lista. La **firma** autentica la lista si confías en la clave de Ubuntu; la **huella** permite comprobar los bytes de tu copia. Si la firma es correcta pero la huella no coincide, todavía no puedes usar el archivo.

**Antes de empezar:** Ten la arquitectura del equipo y una edición compatible. Trabaja en tu sistema actual, sin arrancar la descarga. Consulta: [02](02-elige-y-prueba-linux.md).

**Meta:** elegir la imagen correcta y comprobarla antes de arrancar. No necesitas grabar un USB ni instalar Linux para hacer este capítulo. **Tiempo estimado:** 12 minutos, sin contar la descarga.

## 1. Elige la imagen de instalación correcta

**¿Por qué?** Una edición de servidor o una imagen para otro procesador puede no servir para la práctica de escritorio.

**¿Para qué?** Para descargar una sola vez lo que necesitas y saber exactamente qué archivo revisar.

**¿Cómo?** Abre el [directorio oficial de versiones de Ubuntu](https://releases.ubuntu.com/), elige una versión Desktop LTS con soporte y confirma su arquitectura. `amd64` significa x86-64, tanto para procesadores Intel como AMD compatibles; no significa «solo AMD». Si tu equipo es ARM, comprueba qué imagen y herramienta admite tu modelo. El siguiente capítulo sigue la ruta x86-64. Descarga el archivo `.iso`, `SHA256SUMS` y `SHA256SUMS.gpg` de la misma versión; anota el nombre completo de la ISO. Una ISO es un archivo que la máquina virtual puede leer como un disco de instalación.

**¿Cuándo usarlo?** Antes de una práctica en máquina virtual o de preparar un USB de prueba.

![Maqueta de un listado oficial: selección Desktop para x86-64 y los dos archivos de verificación de la misma versión.](../assets/03-1-elegir-iso.svg)

## 2. Comprueba de quién viene la referencia y si coincide la ISO

**¿Por qué?** Una descarga puede quedar incompleta. Además, encontrar una huella que coincide en un sitio desconocido no prueba su origen.

**¿Para qué?** SHA-256 genera una huella del contenido. La firma digital valida el archivo de huellas contra una clave oficial que ya comprobaste. Son dos comprobaciones distintas.

**¿Cómo?** Sigue la [verificación oficial de Canonical](https://documentation.ubuntu.com/security/software-integrity/image-verification/) para obtener y comprobar la clave oficial, y verificar la firma de `SHA256SUMS`. «No public key» significa que todavía no verificaste la firma. Luego calcula la huella de **tu ISO**, no la de `SHA256SUMS`. Si nunca abriste una terminal, primero abre la carpeta donde guardaste los tres archivos. En Windows 11 puedes usar el menú de la carpeta **Abrir en Terminal** y elegir PowerShell; en Ubuntu, el menú **Abrir en una terminal** cuando esté disponible. Si abres la terminal desde el menú general, para situarte en la carpeta escribe `cd` y un espacio, arrastra la carpeta desde el explorador a la terminal si tu aplicación lo permite, verifica la ruta antes de pulsar Intro. Si tiene espacios y no quedó entre comillas, añade comillas dobles alrededor de la ruta. Puedes comprobar que ves la ISO con `ls` antes de calcular su huella. Si no puedes llegar a la carpeta, detente; no necesitas modificar permisos.

Desde esa carpeta, usa solo la opción de tu sistema y sustituye `TU-ARCHIVO.iso` por el nombre real:

| Sistema | Comando |
|---|---|
| Windows, PowerShell | `Get-FileHash -Algorithm SHA256 -LiteralPath './TU-ARCHIVO.iso'` |
| Linux | `sha256sum -- './TU-ARCHIVO.iso'` |
| macOS | `shasum -a 256 './TU-ARCHIVO.iso'` |

Compara los 64 caracteres hexadecimales con la línea de ese archivo exacto en el `SHA256SUMS` ya autenticado. Mayúsculas y minúsculas son equivalentes. Si la firma queda sin verificar o la huella no coincide, no arranques la imagen: vuelve a la fuente oficial y repite. Una huella que coincide con una lista no autenticada solo confirma coincidencia con esa lista.

**¿Cuándo usarlo?** Cada vez que cambies de versión, arquitectura o archivo descargado, aunque el nombre se parezca.

![Maqueta de comprobación: firma verificada primero y huella completa coincidente después; las huellas abreviadas solo ilustran.](../assets/03-2-verificar.svg)

**Aplica la idea:** alguien descarga una ISO que no coincide con la huella de la lista firmada. Redacta en una frase qué resultado sí conoce, qué resultado falta y por qué no debería arrancar la ISO.

## Elige cómo continuar

**Comprueba:** registra en una nota privada «archivo exacto · firma verificada sí/no · SHA-256 coincide sí/no». Si ambos resultados son positivos, elige una ruta:

- **Quieres aprender dentro de tu sistema actual:** sigue el [capítulo 04 para instalar en un disco virtual](04-instala-linux-en-una-maquina-virtual.md). No necesitas preparar un USB.
- **Quieres probar el Wi-Fi, el sonido u otro periférico del equipo físico:** vuelve a la [prueba opcional del capítulo 02](02-elige-y-prueba-linux.md#2-haz-una-prueba-desde-un-usb-sin-abrir-el-instalador). Usa solo un USB propio que puedas borrar; no selecciones instalar Ubuntu.

Si la firma no se pudo verificar o la huella no coincide, no uses la ISO en ninguna de las dos rutas.

## Comprueba tu autonomía

**Datos para las actividades:** Fichas ficticias Ubuntu Desktop amd64, Desktop ARM y servidor amd64. Equipo x86-64 de escritorio. Nombre exacto aula-desktop-amd64.iso (inventado); dos registros de verificación: firma válida y hash igual/desigual.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Clasifica tres fichas: amd64, ARM y servidor; selecciona la adecuada para un equipo x86-64 de escritorio. | Tres fichas clasificadas por arquitectura y edición con selección justificada para el caso x86-64. |
| Intermedia · transfiere | En una tabla ficticia, compara firma válida/huella igual frente a firma válida/huella distinta y decide qué hacer. | Tabla que contrasta firma y huella por separado y registra la decisión de uso en ambos casos. |
| Difícil · decide | Diseña un registro para una ISO con firma ausente, sin arrancarla; expón cómo conseguir una referencia fiable. | Registro del nombre exacto, procedencia y controles pendientes, con criterio de no arranque mientras falte una comprobación. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-03) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-03).

**Recuperación activa:**

- **24 horas:** Una ISO ficticia tiene hash igual pero clave no confirmada. Explica qué condición falta y qué autorización no puedes dar.
- **7 días (repaso individual):** Fichas ficticias para equipo de escritorio x86-64: A aula-desktop-amd64.iso, firma autenticada y huella coincide; B aula-desktop-arm64.iso, firma autenticada y huella coincide; C aula-server-amd64.iso, huella coincide con lista no autenticada. Clasifica arquitectura, edición y controles y justifica cuál considerarías.
- **30 días (repaso individual):** Un compañero calcula la huella de SHA256SUMS en vez de la ISO y no verifica la firma, pero quiere arrancar el archivo. Identifica dos comprobaciones diferentes que faltan y diseña el registro que exigirías.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-03).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](04-instala-linux-en-una-maquina-virtual.md).
