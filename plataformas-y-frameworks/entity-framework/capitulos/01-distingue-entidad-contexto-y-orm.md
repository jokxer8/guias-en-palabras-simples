# 01 · Distingue entidad, contexto y ORM

[Preparación inicial: lectura o laboratorio](../PREPARA-TU-ENTORNO.md)

[← Portada](../README.md)

Imagina que una biblioteca pequeña registra libros. En su aplicación, cada libro tiene un identificador y un título; en la base existen filas con esos datos. ¿Cómo pasa la información de una clase escrita en C# a una fila? EF6 es una biblioteca que nos ayuda a relacionar esas dos formas sin eliminar la necesidad de entender la base de datos.


### Antes de continuar

**Requisitos:** Papel y lápiz; no necesitas instalar un servidor ni dar datos de conexión. La primera ejecución se prepara en 02.

**Explora antes de aprender:** Distingue un registro, identificador y tabla; empieza en papel sin conexión. Escribe lo que imaginas; no se espera vocabulario técnico todavía. Compáralo con la explicación de este mismo capítulo.

**La regla que vamos a investigar:** ORM relaciona clases y tablas; contexto gestiona operaciones; motor persiste.

## Las piezas que vas a usar

- **Tabla y fila:** una tabla reúne registros de una misma clase de información. Cada fila representa un registro concreto. Una columna representa un atributo, como título.
- **Clase y objeto:** una clase describe qué datos puede tener algo; un objeto es una instancia concreta de esa descripción. Una propiedad es un campo accesible de esa descripción, por ejemplo, Titulo.
- **Entidad:** objeto del modelo que EF6 puede identificar y asociar con datos persistidos. Una clave identifica un registro; no confundas título con clave, porque dos libros pueden tener el mismo título.
- **ORM:** mapeo objeto-relacional. Un ORM ayuda a traducir operaciones sobre objetos en operaciones que el motor de bases de datos entiende.
- `DbContext` representa una sesión de trabajo con el modelo y la base; `DbSet` representa el conjunto de entidades de un tipo que puedes consultar y modificar. Son nombres de tipos de EF6, no tablas físicas.
- **Proveedor:** puente entre EF6 y un motor (por ejemplo, SQL Server). **Motor:** programa que almacena y consulta los datos. El ORM no reemplaza al motor.
- **Code First** significa que describimos el modelo mediante clases y configuración. Database First comienza desde una base existente; estudiaremos ambos caminos sin usar bases reales.
- **EF6 y EF Core** son productos diferentes. Para EF6 usaremos el paquete EntityFramework y el espacio de nombres System.Data.Entity; para EF Core son distintos. En este recorrido no los mezclaremos.


### ¿Por qué?

Sin un mapa del proceso, resulta fácil pensar que crear un objeto equivale a guardar una fila. Son operaciones distintas.

### ¿Para qué?

Para distinguir cuál pieza tiene una responsabilidad concreta al consultar, guardar o diagnosticar un dato.

## Del ejemplo a una hipótesis

**Predice primero:** Dibuja objeto libro con Id 1; predice dónde existe antes y después de guardar. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


Diseña primero una ficha de un libro ficticio: identificador 1, título «Viaje al faro». En esta ocasión no escribiremos código ni conectaremos un motor.

| Paso | Qué existe | Dónde |
|---|---|---|
| 1 | Clase Libro con su identificador y título | Código |
| 2 | Objeto de título Viaje al faro | Memoria |
| 3 | Sesión que registra el cambio y solicita guardarlo | DbContext |
| 4 | Instrucción que el motor puede ejecutar | Proveedor |
| 5 | Fila confirmada en la tabla | Base de datos |

Si cierras el programa después del paso 2, no puedes afirmar que el libro quedó guardado. Predice qué deberías observar en una nueva sesión después del paso 5: una consulta normal debería recuperar la fila si guardamos correctamente y consultamos la misma base.

En el próximo capítulo construiremos ese recorrido con C# y un entorno local desechable. Si no tienes herramientas, puedes realizar completamente la ficha y la práctica conceptual. No instales paquetes por iniciativa propia en proyectos existentes. Si lees una guía que usa Microsoft.EntityFrameworkCore, identifica que se refiere a EF Core, no al EF6 de este recorrido.


![La aplicación trabaja con objetos y el contexto comunica con el proveedor y el motor.](../assets/mapa-01.svg)


</details>

### ¿Cuándo usarlo?

Al construir o mantener aplicaciones que trabajan con modelos de datos en EF6. Aún debes conocer claves, consultas, transacciones y restricciones; EF6 no es una garantía automática de integridad.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Representa dos entidades Libro con nombre igual y claves diferentes.

**Aceptación:** Entrega dos entidades y filas con claves únicas; explica por qué nombre repetido no significa misma entidad.

#### 2 · Intermedia — transferencia

Una sala de herramientas lleva un inventario ficticio. Define en papel una entidad Herramienta con identificador y nombre. Dos herramientas pueden llamarse «Martillo». Asigna claves distintas, representa sus filas y describe qué debería pasar si creas un objeto sin guardar, y qué deberías comprobar después de guardarlo en otra sesión.

**Aceptación:** Dibuja fichas en memoria y filas de tabla, predice vistas antes y después de guardar y qué evidencia falta.

#### 3 · Difícil — creación y diagnóstico

Dibuja catálogo con tres objetos ficticios: Id 1 Atlas, Id 2 Sol, Id 3 Mar. Supón que únicamente 1 y 2 se guardaron correctamente; el 3 permanece en memoria. Explica qué observaría un nuevo contexto sobre la misma base y qué falta verificar en un entorno real.

**Incidencia sin causa revelada:** Una ficha visible en pantalla desaparece al reabrir. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Entrega esquema de tres objetos, distingue los persistidos de los no guardados y explica qué confirmaría consultar desde otro contexto.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dibuja dos objetos L3 y L4 con título "Atlas"; solo L3 se guarda. Qué recuperaría un contexto nuevo? Explica qué evidencia diferencia fila y objeto.
- **7 días:** Dibuja las fichas Id 7 y 8 con título «Mapa», y una tercera Id 9 aún solo en memoria. Distingue clase/objeto/fila y qué recupera un contexto distinto.
- **30 días:** Un reporte concluye que hay tres filas porque ve tres objetos; solo dos se confirmaron. Distingue qué observación demostraría persistencia y qué no.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01).
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Actividad conceptual; no se ejecutó código.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Documentación EF6](https://learn.microsoft.com/en-us/ef/ef6/) · [Code First con una base nueva](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/new-database).

[← Portada](../README.md)

**Siguiente:** [Siguiente · capítulo 02](02-crea-tu-primer-modelo-y-consulta.md) cuando hayas terminado las prácticas.
