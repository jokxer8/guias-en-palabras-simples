# 13 · Objetos, jerarquías y disparadores

[← Capítulo 12](12-excepciones-registros-de-error-y-paquetes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-diccionario-indices-planes-y-particiones.md)

## Antes de empezar: recupera y anticipa

Un catálogo de áreas tiene una raíz y subáreas, y una ficha de existencias no debe aceptar cantidades negativas. Recupera [claves](04-tablas-claves-restricciones-y-secuencias.md), [consultas](05-combinaciones-paginacion-y-cte.md) y [excepciones](12-excepciones-registros-de-error-y-paquetes.md). Trabajaremos con un árbol pequeño sin crear objetos en ninguna base.

## Las piezas antes de escribir código

- Un objeto de esquema es una estructura nombrada, como una tabla o vista. Un **tipo objeto** de Oracle agrupa atributos bajo un tipo SQL propio, por ejemplo un punto con dos coordenadas; una instancia reúne valores de ese tipo. No confundir tipo objeto con cualquier objeto del esquema. Una tabla con columnas simples también representa estos datos, sin requerir tipos objeto.
- Una jerarquía relaciona cada fila con su padre. `START WITH` elige la raíz; `CONNECT BY PRIOR id = padre` enlaza el identificador de la fila anterior (padre) con el campo padre de la hija. `PRIOR` modifica la expresión que referencia al padre. `LEVEL` indica profundidad empezando en 1. `IS NULL` comprueba ausencia de padre. Para un árbol acíclico, no hace falta tratar ciclos aún.
- Un disparador (trigger) es código almacenado que se ejecuta automáticamente cuando ocurre un evento indicado. `BEFORE INSERT` significa antes de insertar; `FOR EACH ROW` por cada fila; `:NEW.cantidad` representa el valor nuevo de esa fila. En PL/SQL un `IF` decide según una condición; `RAISE_APPLICATION_ERROR(-20001, 'Cantidad negativa')` comunica una excepción al DML. Para una regla simple de no negatividad, suele preferirse una restricción declarativa `CHECK`; el disparador se presenta para reconocer su funcionamiento, no instalarlo. La nulidad es otra regla: un CHECK de no negativos no impone NOT NULL automáticamente.

## Observa, predice y comprueba

Supón una tabla ficticia areas(id, padre) con filas (1,NULL), (2,1), (3,2), (4,1). Antes de leer el resultado, dibuja el árbol. La consulta, que necesita una tabla preparada solo en un entorno de práctica:

```sql
SELECT id, LEVEL AS profundidad
FROM areas
START WITH padre IS NULL
CONNECT BY PRIOR id = padre;
```

`AS profundidad` asigna un nombre a la columna calculada; la sentencia termina con punto y coma. Predice niveles, no orden entre hermanos (no se ha pedido orden). Además, imagina el disparador antes de insertar una fila con cantidad -1, 0 o 3, con regla de rechazo si es menor que cero. Predice los tres casos.

<details><summary>Resultado esperado y explicación</summary>

Nivel: 1→1, 2→2, 3→3, 4→2. El negativo se rechaza; 0 y 3 pasan esa regla. No presupongas orden entre 2 y 4. Un tipo objeto «Punto» con atributos x,y instancia (2,4) conserva los dos valores; no representa por sí mismo una relación padre-hijo.

</details>

Si inviertes el papel de id y padre, no desciendes desde la raíz hacia sus hijos. Si la regla usa menor o igual que cero, rechaza cero incorrectamente. Vuelve a la relación exacta y a menor que cero.

<details><summary>Mapa visual después de tu predicción</summary>

![Objetos; Jerarquía; Disparador](../assets/13-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con datos ficticios de cada caso, sin utilizar instalaciones de producción. Entrega predicción, decisiones, traza y evidencia si cuentas con un entorno desechable autorizado. No confundas la traza con ejecución real.

### Fácil

Filas (10,NULL),(11,10),(12,10),(13,11). Predice todos los niveles con la consulta del ejemplo y explica la dirección de PRIOR. Aceptación: niveles correctos, sin afirmar orden entre hermanos.

### Intermedia

Una medición se representa por tipo objeto Posicion con atributos x,y. Tres instancias son (1,2),(2,1),(1,2); predice cuántas parejas distintas hay y si esto crea automáticamente un árbol. Aceptación: distingue igualdad de atributos de vínculo padre-hijo.

### Difícil

Se propone disparador BEFORE INSERT por fila que rechaza cantidad menor que cero. Predice -2,0,8 e identifica cuándo se evalúa; recomienda alternativa declarativa y explica si resuelve NULL. Aceptación: no rechaza cero, no atribuye control de NULL a la regla.

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra el entorno y qué queda pendiente; no confundas nota con independencia.

- **24 h:** Raíz 3, hija 4, hija de 4 es 5: niveles?
- **7 días:** Tipo objeto con dos atributos: se crea árbol automáticamente?
- **30 días:** Regla menor que cero ante -1 y 0: decide.

Consulta las claves de recuperación en la rectificación solo después del intento.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/13-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Tipos objeto](https://docs.oracle.com/en/database/oracle/oracle-database/26/adobj/) · [Consultas jerárquicas](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Hierarchical-Queries.html) · [Disparadores](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/plsql-triggers.html)

[← Capítulo 12](12-excepciones-registros-de-error-y-paquetes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-diccionario-indices-planes-y-particiones.md)
