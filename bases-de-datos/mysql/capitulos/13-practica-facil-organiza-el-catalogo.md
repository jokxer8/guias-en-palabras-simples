# 13 · Práctica fácil: organiza el catálogo

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Queremos preparar un listado de bebidas disponibles con precio y existencia. En esta práctica de cierre fácil volveremos a utilizar lo aprendido: tipos, filas, filtros, orden y comprobación.

### Antes de escribir

`INT` representa números enteros. `DECIMAL(8,2)` reserva ocho cifras en total, dos después del punto; evita tratar precios como aproximaciones. `VARCHAR(40)` permite guardar texto de hasta 40 caracteres. Los paréntesis definen el tamaño/tipo o agrupan datos; la coma separa columnas y valores. `WHERE existencia > 0` conserva los disponibles; `AND` exige las dos condiciones. `ORDER BY precio,id` ordena por precio y desempata por identificador. `COUNT(*)` cuenta filas; el asterisco representa todas. Usa una base de práctica nueva con permisos autorizados.

![Revisa los datos → Filtra disponibles → Ordena y cuenta](../assets/13-recorrido.svg)

## Recupera y prepara

Recuerda filtro y orden de precio con desempate estable. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. WHERE conserva filas que cumplen; ORDER BY precio,id desempata; COUNT(*) cuenta solo las filas filtradas.

**Predice antes de ejecutar:** Un producto sin existencias entra en el listado aunque sea barato? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Aplicar los filtros en la base permite obtener un catálogo reproducible y comprobar qué registros cumplen la regla.

## ¿Para qué?

Reforzar los bloques esenciales de MySQL desde una tabla inventada sin trabajar con datos reales.

## ¿Cómo?

Abre el cliente de MySQL local autorizado y crea una base desechable con nombre nuevo. Predice el resultado antes de ejecutar.

```sql
CREATE DATABASE guia_catalogo_lab;
USE guia_catalogo_lab;
CREATE TABLE productos(id INT, nombre VARCHAR(40), precio DECIMAL(8,2), existencia INT);
INSERT INTO productos VALUES (1,'Té',65.00,4),(2,'Café',80.50,0),(3,'Jugo',65.00,2);
SELECT id,nombre,precio FROM productos WHERE existencia>0 ORDER BY precio,id;
SELECT COUNT(*) FROM productos WHERE existencia>0;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

El listado esperado es 1/Té/65.00 y 3/Jugo/65.00; contador 2. Café no aparece porque su existencia es cero. Si no coincide, consulta la tabla sin filtro y comprueba tipos y valores.

</details>

## ¿Cuándo usarlo?

Al mostrar artículos que se pueden ofrecer y al justificar un orden de presentación.

## Ensayo guiado

Añade 4/Agua/40.00/5 y 5/Chocolate/95.00/1. Elabora un catálogo disponible con precio máximo de 65.00 que utilice el mismo criterio de orden; calcula el número de registros. Explica por qué el ID 5 no entra aunque tenga existencia. Conserva el SQL y la salida, sin credenciales.

### Repaso de toda la ruta

Además del listado, resuelve estos retos breves. Si todavía no dominas alguno, vuelve al bloque indicado. Las tareas administrativas son propuestas de laboratorio, no instrucciones para tocar datos reales.

| Reto | Capítulos | Entrega esperada |
|---|---|---|
| M1 | 01–03 | Identifica la base y elige tipos para precio, nombre y existencia ausente. Explica el orden y el límite de un listado. |
| M2 | 04–06 | Dibuja tablas de clientes y pedidos con una relación; ensaya una corrección de un pedido de práctica y explica cómo conservar un cliente sin pedidos. |
| M3 | 07–09 | Describe cómo limpiar espacios de un nombre, convertir una hora de forma explícita y extraer un campo JSON; explica la diferencia entre vista e índice. |
| M4 | 10–12 | Planifica cómo reconocer las tablas, restaurar una copia aislada y limitar una cuenta al catálogo. Especifica cómo comprobar el canal TLS y el permiso de lectura. |

### Investiga y modifica

Cambia solo precio máximo y compara los artículos excluidos. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Catálogo de prueba: 1 Pan/20/2, 2 Jugo/40/0, 3 Té/30/4, 4 Agua/20/1.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista productos disponibles por precio e ID. |
| Intermedia | Filtra disponibles con precio máximo 20 y cuenta coincidencias. |
| Difícil | Presenta dos informes (agotados y disponibles) y contrasta sus conteos con el total global; explica por qué Jugo no aparece disponible. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Datos 1/Arroz/15/2,2/Pan/15/0,3/Leche/18/1,4/Té/15/1: disponibles ordenados por precio e ID.
- **7 días:** Filtra disponibles<=15 y cuenta.
- **30 días:** Compara agotados/disponibles después de añadir 5/Sopa/20/0 y reconcilia cinco filas.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental de MySQL 8.4; la ejecución en servidor de laboratorio y la prueba de acceso quedan pendientes.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/select.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/fixed-point-types.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](12-crea-una-cuenta-con-acceso-de-lectura.md)

**Siguiente, después de practicar:** [Capítulo 14](14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md).
