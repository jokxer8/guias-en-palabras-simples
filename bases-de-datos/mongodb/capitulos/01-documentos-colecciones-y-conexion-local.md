# 01 · Documentos, colecciones y conexión local

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Inserta y consulta documentos

## Empieza por la idea

Imagina una biblioteca donde cada libro tiene una ficha. Algunas fichas indican número de páginas y otras incluyen una lista de temas. MongoDB conserva esas fichas como documentos. Hoy solo vas a identificar un servidor y un espacio de trabajo; no crearás registros todavía.

## ¿Por qué?

Una ventana de consola abierta no demuestra que estés conectado al servidor que esperabas. Antes de guardar algo, comprueba dónde estás.

## ¿Para qué?

Distinguir motor, cliente, base, colección y documento. Identificar versión y base seleccionada.

## ¿Cómo?

![La terminal abre mongosh, que consulta al servidor local, y elige una base con colecciones.](../assets/01-recorrido.svg)

### Las piezas antes de escribir

- **Servidor**: proceso que guarda y consulta información. `mongod` es el servicio; `mongosh` es el cliente interactivo, no el servidor.
- **Base**: espacio que reúne colecciones relacionadas. Una **colección** contiene documentos; un **documento** es una ficha formada por campos y valores. BSON es el formato binario de documentos usado por MongoDB y conserva tipos además de texto.
- **Terminal**: ventana para introducir comandos del sistema; una vez dentro de mongosh, escribes operaciones de MongoDB. La dirección `localhost` identifica este mismo equipo, y `27017` es el puerto habitual, no obligatorio. En una dirección de conexión `mongodb://` identifica el protocolo y los dos puntos que preceden al puerto separan equipo y puerto; las comillas agrupan la dirección en un argumento.
- `db` representa la base actual de tu sesión. El punto separa el objeto de la operación; `getName` pregunta su nombre y `version` pide la versión del servidor. Los paréntesis vacíos `()` invocan una operación sin argumentos.
- `use` selecciona una base para esta sesión; va seguido de un espacio y el nombre. Seleccionar no crea todavía una base persistente. `show collections` solicita los nombres de sus colecciones. Son instrucciones propias de mongosh, no SQL ni comandos de PowerShell.

### Paso 1: abre el cliente

Solo si el motor de laboratorio está activo en el puerto habitual y tienes acceso autorizado, escribe en la terminal:

```text
mongosh "mongodb://localhost:27017"
```

Si tu laboratorio usa autenticación, utiliza su conexión aprobada y deja que el cliente solicite la clave; no la escribas en el comando. Si no hay servidor o aparece un error de conexión, detente. No cambies autenticación, puertos ni firewall.

### Paso 2: comprueba el contexto

Ya **dentro de mongosh**, predice qué debería devolver la primera línea. Ejecuta una línea cada vez.

```javascript
db.version()
db.getName()
use biblioteca_lab
db.getName()
show collections
```

La versión depende del entorno. El primer nombre identifica la base que estaba seleccionada; el segundo debe ser biblioteca_lab. En un laboratorio nuevo, sin colecciones para esa base, la última lista estará vacía. Si aparecen colecciones existentes, no escribas sobre ellas en el capítulo siguiente: usa otra base desechable autorizada.

**Resultado esperado:** nombre y versión obtenidos, sin insertar documentos. Al cambiar de base, la versión del mismo servidor no cambia. Un nombre elegido no demuestra que ya existan documentos. Si escribes la operación en la terminal normal, no será reconocida: abre mongosh primero.

## ¿Cuándo usarlo?

Antes de practicar cualquier escritura y al retomar una conexión de laboratorio.

### Practica y comprueba

En el mismo servidor, selecciona una base desechable distinta llamada museo_lab. Predice qué datos deben cambiar y qué datos deben permanecer iguales respecto de biblioteca_lab; anota resultados, no contraseñas, y explica por qué no hay una colección nueva todavía.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[Conexión oficial](https://www.mongodb.com/docs/mongodb-shell/connect/) · [Documentos](https://www.mongodb.com/docs/manual/core/document/) · [Nombre de base](https://www.mongodb.com/docs/manual/reference/method/db.getName/) · [Versión](https://www.mongodb.com/docs/manual/reference/method/db.version/)

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Inserta y consulta documentos
