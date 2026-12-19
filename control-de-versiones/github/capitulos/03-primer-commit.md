# 03 · Tu primer commit, sin usar la terminal

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](02-primer-issue.md) · [Siguiente →](04-ramas-y-pull-requests.md)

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

**Ponlo a prueba:** Escribe una tercera tarea ficticia y elige si estará hecha o pendiente. Antes de guardar, predice cómo se verá y usa la vista previa para verificarlo.

## Comprueba que funcionó

- [ ] `ejemplo.md` aparece en **Code** y muestra la lista.
- [ ] **History** contiene **Agregar lista de estudio**, y el cambio corresponde a ese archivo.

**¿No ves el archivo?** Comprueba que estés mirando la misma rama en la que guardaste el commit. Si solo viste las casillas en **Preview**, aún no guardaste el archivo. Confirma también que escribiste el nombre con la extensión `.md`.

Deja abierto el issue **Agregar un ejemplo al README** de la guía anterior: ya creaste el archivo de ejemplo, pero todavía no lo explicaste en el README. Ese será el trabajo de la próxima guía.

[GitHub: crear archivos](https://docs.github.com/es/repositories/working-with-files/managing-files/creating-new-files) · [GitHub: historial del archivo y del repositorio](https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits#differences-between-commit-views)
