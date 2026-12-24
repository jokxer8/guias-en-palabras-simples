# 01 · Distingue entidad, contexto y ORM

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Crea tu primer modelo y consulta local

Imagina que una biblioteca pequeña registra libros. En su aplicación, cada libro tiene un identificador y un título; en la base existen filas con esos datos. ¿Cómo pasa la información de una clase escrita en C# a una fila? EF6 es una biblioteca que nos ayuda a relacionar esas dos formas sin eliminar la necesidad de entender la base de datos.

## Las piezas que vas a usar

- **Tabla y fila:** una tabla reúne registros de una misma clase de información. Cada fila representa un registro concreto. Una columna representa un atributo, como título.
- **Clase y objeto:** una clase describe qué datos puede tener algo; un objeto es una instancia concreta de esa descripción. Una propiedad es un campo accesible de esa descripción, por ejemplo, Titulo.
- **Entidad:** objeto del modelo que EF6 puede identificar y asociar con datos persistidos. Una clave identifica un registro; no confundas título con clave, porque dos libros pueden tener el mismo título.
- **ORM:** mapeo objeto-relacional. Un ORM ayuda a traducir operaciones sobre objetos en operaciones que el motor de bases de datos entiende.
- `DbContext` representa una sesión de trabajo con el modelo y la base; `DbSet` representa el conjunto de entidades de un tipo que puedes consultar y modificar. Son nombres de tipos de EF6, no tablas físicas.
- **Proveedor:** puente entre EF6 y un motor (por ejemplo, SQL Server). **Motor:** programa que almacena y consulta los datos. El ORM no reemplaza al motor.
- **Code First** significa que describimos el modelo mediante clases y configuración. Database First comienza desde una base existente; estudiaremos ambos caminos sin usar bases reales.
- **EF6 y EF Core** son productos diferentes. Para EF6 usaremos el paquete EntityFramework y el espacio de nombres System.Data.Entity; para EF Core son distintos. En este recorrido no los mezclaremos.

![La aplicación trabaja con objetos y el contexto comunica con el proveedor y el motor.](../assets/mapa-01.svg)

### ¿Por qué?

Sin un mapa del proceso, resulta fácil pensar que crear un objeto equivale a guardar una fila. Son operaciones distintas.

### ¿Para qué?

Para distinguir cuál pieza tiene una responsabilidad concreta al consultar, guardar o diagnosticar un dato.

### ¿Cómo?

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

### ¿Cuándo usarlo?

Al construir o mantener aplicaciones que trabajan con modelos de datos en EF6. Aún debes conocer claves, consultas, transacciones y restricciones; EF6 no es una garantía automática de integridad.

### Práctica

Una sala de herramientas lleva un inventario ficticio. Define en papel una entidad Herramienta con identificador y nombre. Dos herramientas pueden llamarse «Martillo». Asigna claves distintas, representa sus filas y describe qué debería pasar si creas un objeto sin guardar, y qué deberías comprobar después de guardarlo en otra sesión.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Actividad conceptual; no se ejecutó código.

Fuentes: [Documentación EF6](https://learn.microsoft.com/en-us/ef/ef6/) · [Code First con una base nueva](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/workflows/new-database).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Crea tu primer modelo y consulta local
