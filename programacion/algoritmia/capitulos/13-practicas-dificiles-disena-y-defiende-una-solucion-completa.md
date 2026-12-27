# 13 · Prácticas difíciles: diseña y defiende una solución completa

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras orden estable e índice.

Empate estable conserva el orden de llegada; un código único permite distinguir fichas; O(n) indica almacenamiento proporcional, O(n log n) describe crecimiento de referencia, no tiempo exacto.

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

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
El ordenamiento cuesta O(n log n) y el índice ocupa O(n) memoria adicional. Sirve cuando vas a repetir consultas por código; para una consulta ocasional, recorrer la lista puede bastar.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Referencia oficial](https://docs.python.org/3/howto/sorting.html)

[Anterior](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md) · [Volver a Programación](../../README.md)

## Tres retos independientes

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

- Hoy: explica qué decisión tomaste; registra ninguna ayuda, una pista, varias o solución consultada.
- 24 horas: repite el reto fácil con un dato o nombre distinto.
- 7 días: combina el caso intermedio con orden estable e índice.
- 30 días: resuelve otro caso difícil con datos ficticios y explica los límites del método.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.
