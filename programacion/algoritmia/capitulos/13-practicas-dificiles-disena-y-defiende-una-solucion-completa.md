# 13 · Prácticas difíciles: diseña y defiende una solución completa

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras orden estable e índice.

Un empate estable conserva el orden de llegada; un código único permite distinguir fichas. Un índice es una tabla auxiliar que asocia cada código con su dato. Si tienes tres fichas, puedes dibujar tres filas; con seis fichas, seis filas. El tamaño aumenta junto con el número de fichas, lo que abreviaremos como O(n), donde n es la cantidad de fichas. No se requiere aprender notación de crecimiento más avanzada para estas prácticas.

**Predice antes de comprobar:** Predice orden cuando empatan dos horas y define decisión para ID duplicado.

## Antes de seguir

El mismo pedido tiene dos datos con funciones distintas: la hora decide dónde se muestra y el código decide cuál buscas. Necesitas un orden estable, es decir, que no cambie la llegada relativa de los empates, y un índice, una tabla de búsqueda por código. Escribe una prueba para cada regla antes de combinarlas.

## ¿Por qué?
La tienda necesita un listado por hora y poder consultar un pedido por su código. Si dos pedidos tienen la misma hora, conserva el orden en que llegaron.

## ¿Para qué?
Ordena por hora sin perder empates. Construye un índice por código y rechaza códigos duplicados antes de usarlo. Haz pruebas con lista vacía, empate y código ausente.

## ¿Cómo?

![Recorrido: Ordenar por hora, Consultar por código, Comprobar empates](../assets/13-recorrido.svg)

### Pedidos con hora repetida

Llegan P3 a las 09:00, P1 a las 08:30 y P2 a las 09:00. Predice el orden y la respuesta a las consultas P2 y X antes de leer la rectificación.

En papel, forma primero una tabla código→hora, verificando si el código ya aparece antes de agregar cada fila. Haz una segunda copia con los pedidos ordenados por hora mediante inserción (capítulo 07), moviendo solo elementos estrictamente mayores, y consulta P2 en la tabla. Escribe los resultados antes de abrir la rectificación. Cambia un código a P3 y predice si podría construirse una tabla con claves únicas. Python es opcional, no requisito.

## ¿Cuándo usarlo?
La inserción puede exigir muchas comparaciones si los datos llegan invertidos: para n fichas, hasta 0+1+…+(n−1). La tabla auxiliar guarda una fila por pedido válido. Si eliges otro algoritmo de orden, el costo puede cambiar; para una consulta ocasional, recorrer la lista puede bastar.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Referencia oficial](https://docs.python.org/3/howto/sorting.html)

[Anterior](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md) · [Volver a Programación](../../README.md)

## Tres retos independientes

Para la búsqueda de código, declara explícitamente posiciones desde 1; la hora no es el identificador.

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Ordena A 10:00, B 09:00, C 10:00. **Aceptación:** Muestra el orden final y verifica que el empate conserva el orden de llegada.

### Intermedia · transfiere

Diseña búsqueda por código para A,B,C; prueba B, X y lista vacía. **Aceptación:** Define el contrato de búsqueda por código y muestra una prueba de hallazgo, una de ausencia y otra de lista vacía.

### Difícil · decide

Diseña entrega de citas con D 12:00, E 11:00, F 12:00, después otro D; conserva original, rechaza duplicado y justifica costo. **Aceptación:** Diseña un procedimiento que preserve el original, detecte el código repetido, ordene los registros válidos y justifique su costo y casos de prueba.

**Diagnóstico:** Si un índice oculta una ficha, prueba duplicado antes de aceptar el mapa.

[Pistas graduales](../practicas/13-pistas-3-0.md) · [Rectifica tu solución](../practicas/13-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Ordena G 07:00, H 06:00, I 07:00 sin romper empate.
- 7 días: Define búsqueda por código G,H,I y comprueba H, Z y [] determinando una ausencia.
- 30 días: Entregan G 08:00, H 07:00, I 08:00, luego G 06:00; conserva datos originales, rechaza repetido y prueba orden de salida.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Volver a la guía](../README.md).
