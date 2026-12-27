# 03 · Tu primer commit, sin usar la terminal

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](02-primer-issue.md) · [Siguiente →](04-ramas-y-pull-requests.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras historial y mensaje.

Commit identifica una versión; editor web muestra cambios y vista previa; mensaje explica qué cambió; ruta localiza archivo.

**Predice antes de comprobar:** Predice qué verá historial tras agregar archivo y modifica una línea.

**Antes de empezar:** Usa el repositorio que ya creaste; conserva abierto el issue del 02. Consulta: [01](01-repositorio-y-readme.md).

**Meta:** crear `ejemplo.md` y encontrar el cambio guardado en el historial. **Tiempo estimado:** 5 minutos. Usa tu repositorio privado `mi-primer-proyecto`.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: crea archivos en GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/creating-new-files).

Un **commit** es un punto guardado en el historial del proyecto. Lleva un mensaje que cuenta qué cambió. Es como guardar una versión de tu trabajo con una etiqueta que luego puedes reconocer.

![Maqueta de tres pasos: crear ejemplo.md, guardarlo con el mensaje Agregar lista de estudio y encontrar ese mensaje en History.](../../../assets/ejemplo-commit.svg)

El archivo `.md` contiene texto con marcas. En la lista de ejemplo, el guion inicia el elemento, `[x]` marca una tarea hecha y `[ ]` una pendiente. **Preview** muestra esas marcas como casillas, pero no crea un registro. **History** permite volver a lo que sí guardaste.

## 1. Crear y previsualizar el archivo

- **¿Por qué?** Ver cómo quedará el texto antes de guardarlo ayuda a detectar una lista mal escrita.
- **¿Para qué?** Para preparar una lista de estudio en un archivo de ejemplo sin tocar el README.
- **¿Cómo?** En **Code → Add file → Create new file**, nombra el archivo `ejemplo.md`. Usa la lista de abajo como modelo, conserva las dos tareas iniciales y pulsa **Preview** para ver las casillas.
- **¿Cuándo usarlo?** Cuando agregues una nota o un ejemplo en Markdown y quieras revisar cómo se leerá.

![Maqueta: Code › Add file › Create new file. Comprueba las casillas con Preview. Ver las casillas aún no guarda el archivo.](../../../assets/interfaz/03-1-crear-archivo.svg)

```markdown
# Lista de estudio

## Actividades

- [x] Crear mi primer repositorio
- [ ] Repasar GitHub
```

## 2. Guardar el cambio (commit)

- **¿Por qué?** Un mensaje como «Agregar lista de estudio» se reconoce mejor que «Cambios» semanas después.
- **¿Para qué?** Para dejar en el historial un registro de qué se añadió y cuándo.
- **¿Cómo?** Pulsa **Commit changes…** y escribe `Agregar lista de estudio`. En tu repositorio privado de práctica, elige guardar en la rama actual (normalmente `main`) si GitHub lo permite. Confirma con **Commit changes**. En un proyecto compartido, sigue sus reglas de revisión.
- **¿Cuándo usarlo?** Al terminar un cambio con sentido propio, como añadir un ejemplo o corregir una instrucción.

![Maqueta: Editor › Commit changes…. El mensaje identifica el cambio guardado. El archivo queda visible al volver a Code.](../../../assets/interfaz/03-2-guardar-commit.svg)

## 3. Consultar el historial del archivo

- **¿Por qué?** Ver el archivo actual no siempre te dice en qué cambio apareció cada parte.
- **¿Para qué?** Para identificar qué commit añadió el archivo y comprobar las líneas guardadas.
- **¿Cómo?** Abre `ejemplo.md`, pulsa **History**, busca **Agregar lista de estudio** y abre el commit para ver el archivo y sus líneas nuevas.
- **¿Cuándo usarlo?** Después de guardar un cambio para comprobarlo, o más adelante cuando necesites saber qué se modificó.

![Maqueta: Code › ejemplo.md › History. Busca el mensaje que acabas de escribir. Verifica el mensaje y el archivo del cambio.](../../../assets/interfaz/03-3-historial-archivo.svg)

### Comprueba qué revisión tiene el destino

En la carpeta del proyecto, `ejemplo.md` es hermano de README, por eso un enlace desde README puede escribir `ejemplo.md` sin anteponer una carpeta. Para llegar a la sección «Actividades», añade el fragmento: `ejemplo.md#actividades`. Recuerda la forma de escribir enlaces del [capítulo 01](01-repositorio-y-readme.md#cómo-llegar-a-otro-archivo-o-a-una-sección).

Ahora imagina que editas ese encabezado para que diga «Actividades de estudio», pero aún no guardas el cambio. Predice cuál de los dos fragmentos funciona en el archivo guardado y cuál correspondería al texto de la vista previa. Cuando hagas un cambio real, compara la revisión guardada con la vista previa y actualiza las referencias que dependan de ese encabezado. No atribuyas a una revisión un destino que solo existe en el editor. En esta actividad guiada conserva el encabezado «Actividades», que reutilizarás en el 04.

**Ponlo a prueba:** Escribe una tercera tarea ficticia y elige si estará hecha o pendiente. Antes de guardar, predice cómo se verá y usa la vista previa para verificarlo.

## Comprueba que funcionó

- [ ] `ejemplo.md` aparece en **Code** y muestra la lista.
- [ ] **History** contiene **Agregar lista de estudio**, y el cambio corresponde a ese archivo.

**¿No ves el archivo?** Comprueba que estés mirando la misma rama en la que guardaste el commit. Si solo viste las casillas en **Preview**, aún no guardaste el archivo. Confirma también que escribiste el nombre con la extensión `.md`.

Deja abierto el issue **Agregar un ejemplo al README** de la guía anterior: ya creaste el archivo de ejemplo, pero todavía no lo explicaste en el README. Ese será el trabajo de la próxima guía.

[GitHub: crear archivos](https://docs.github.com/es/repositories/working-with-files/managing-files/creating-new-files) · [GitHub: historial del archivo y del repositorio](https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits#differences-between-commit-views)

## Tres retos independientes

Usa nota.md, añade «Horario: 8». En la intermedia separa corrección de título y adición de enlace; para la difícil el editor muestra «Hola 2», historial A contiene «Hola 1».

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Escribe nota ficticia con una línea y mensaje preciso. **Aceptación:** Muestra el contenido del archivo y el identificador o representación de su registro con mensaje descriptivo.

### Intermedia · transfiere

Registra dos cambios conceptualmente diferentes en dos versiones. **Aceptación:** Distingue dos entradas de historial por sus cambios y explica por qué cada mensaje refleja su objetivo.

### Difícil · decide

Alguien afirma que editar equivale a guardar; demuestra por qué no con vista previa e historial. **Aceptación:** Contrasta el texto editado con una revisión confirmada; identifica qué evidencia permite afirmar que fue registrada.

**Diagnóstico:** Si archivo no aparece, verifica rama y commit.

[Pistas graduales](../practicas/03-pistas-3-0.md) · [Rectifica tu solución](../practicas/03-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Redacta mensaje preciso para añadir teléfono ficticio de prueba al archivo datos.md.
- 7 días: Maqueta registro A agrega enlace y B corrige un título: separa mensajes y diferencia.
- 30 días: Un editor previsualiza «Hola 2» pero historial sigue en «Hola 1». Explica el estado y qué comprobación harías.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 04](04-ramas-y-pull-requests.md).
