# 01 · Documentos, colecciones y conexión local

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Si dispones de laboratorio práctico, usa mongosh conectado a un motor desechable autorizado. Si no, usa las fichas de papel de esta lección y marca ejecución pendiente. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Fichas ficticias: sala aula_lab sin colecciones y biblioteca_lab con libros; misma versión. Identifica cuál colección corresponde y que seleccionar una base no prueba persistencia. No necesitas recordar una lección precedente. Puedes responder sin equipo. Si quieres ejecutar, sigue la [preparación desde cero](../PREPARA-TU-ENTORNO.md).

**Piezas que necesitas reconocer.** mongosh recibe instrucciones, URI se refiere a conexión; use selecciona base de sesión, db.getName() devuelve nombre y db.version() versión del servidor. No uses credenciales reales.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Imagina una biblioteca donde cada libro tiene una ficha. Algunas fichas indican número de páginas y otras incluyen una lista de temas. MongoDB conserva esas fichas como documentos. Hoy solo vas a identificar un servidor y un espacio de trabajo; no crearás registros todavía.

## ¿Por qué?

Una ventana de consola abierta no demuestra que estés conectado al servidor que esperabas. Antes de guardar algo, comprueba dónde estás.

## ¿Para qué?

Distinguir motor, cliente, base, colección y documento. Identificar versión y base seleccionada.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![La terminal abre mongosh, que consulta al servidor local, y elige una base con colecciones.](../assets/01-recorrido.svg)

</details>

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

Pega las órdenes una a una en la consola interactiva mongosh. `use nombre` y `show collections` son ayudas del intérprete, no instrucciones JavaScript válidas en un archivo .js común; `db.getName()` y `db.version()` sí tienen forma de llamadas a métodos. La versión no identifica de forma única el servidor: compara primero la conexión autorizada.

```text
db.version()
db.getName()
use biblioteca_lab
db.getName()
show collections
```

La versión depende del entorno. El primer nombre identifica la base que estaba seleccionada; el segundo debe ser biblioteca_lab. En un laboratorio nuevo, sin colecciones para esa base, la última lista estará vacía. Si aparecen colecciones existentes, no escribas sobre ellas en el capítulo siguiente: usa otra base desechable autorizada.

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** nombre y versión obtenidos, sin insertar documentos. Al cambiar de base, la versión del mismo servidor no cambia. Un nombre elegido no demuestra que ya existan documentos. Si escribes la operación en la terminal normal, no será reconocida: abre mongosh primero.

</details>

## ¿Cuándo usarlo?

Antes de practicar cualquier escritura y al retomar una conexión de laboratorio.

## Tres retos independientes

En lectura, usa fichas ficticias A (versión 8.x, biblioteca_lab, sin colecciones), B (8.x, aula_lab, sin colecciones), C (8.x, aula1_lab sin colecciones) y D (8.x, aula2_lab sin colecciones); no son resultados ejecutados. En laboratorio empieza cada caso en sesión nueva autorizada. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Selecciona biblioteca_lab de práctica (ficha nueva con colecciones vacías) y muestra nombre. | Anota base seleccionada y nombre observado, sin insertar documentos. |
| Intermedio | Cambia de biblioteca_lab a aula_lab y compara nombre, versión y colecciones visibles. | Compara nombre y versión antes/después, sin afirmar que selección crea colección. |
| Difícil | En un motor desechable registra fichas nuevas aula1_lab y aula2_lab, versión y límites: no insertes ni asumas que una base seleccionada ya existe físicamente. | Documenta ambos contextos, versión del servidor y limitaciones, sin insertar ni exponer credenciales. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tus resultados](../practicas/01-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. mongosh recibe instrucciones, URI se refiere a conexión. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En el mismo servidor, selecciona una base desechable distinta llamada museo_lab. Predice qué datos deben cambiar y qué datos deben permanecer iguales respecto de biblioteca_lab; anota resultados, no contraseñas, y explica por qué no hay una colección nueva todavía.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[Conexión oficial](https://www.mongodb.com/docs/mongodb-shell/connect/) · [Documentos](https://www.mongodb.com/docs/manual/core/document/) · [Nombre de base](https://www.mongodb.com/docs/manual/reference/method/db.getName/) · [Versión](https://www.mongodb.com/docs/manual/reference/method/db.version/)

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ficha motor ficticio versión 8.x, base aula_lab, colecciones vacías; explica qué devuelve getName.
- **7 días:** Segunda ficha misma versión, base biblioteca_lab, colecciones libros; distingue las selecciones.
- **30 días:** Una consola muestra ventas_real; formula comprobación y detente sin crear documentos.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 02](02-inserta-y-consulta-documentos.md).
