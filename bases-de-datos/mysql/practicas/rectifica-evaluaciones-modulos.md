# Rectifica evaluaciones acumulativas · mysql

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## 01–04 · Catálogo de víveres

VERSION/DATABASE identifican contexto. La consulta LIKE Pan% devuelve IDs 1 y 4; ambos importes iguales, desempata ID. Precio de Agua es 0, Jugo desconocido; notas anteriores son NULL. ALTER de tabla normal puede implicar confirmación, por eso no se trata como rollback.

**Rectificación:** si obtienes otra salida, revisa primero sesión y datos, luego cada condición o paso por separado. Guarda resultado corregido y causa concreta. Una simulación se registra como tal.

## 05–09 · Taller de bicicletas

Luisa 2/40, Noé 1/10, Ana 0/0. UTC−04 corresponde al 26 dic 23:30. Consulta preparada enlaza ID: 1 B-1 y 2 sin banco si se usa COALESCE. Revertir UPDATE restaurará el importe inicial si la tabla es transaccional; no usar DDL en el bloque.

**Rectificación:** si obtienes otra salida, revisa primero sesión y datos, luego cada condición o paso por separado. Guarda resultado corregido y causa concreta. Una simulación se registra como tal.

## 10–15 · Recuperación de existencias

Manzana dos movimientos/7, Pera uno/2; total 3/9. mysqldump --single-transaction y mysql hacia otra base. SHOW CREATE TABLE y filas ordenadas coinciden si restauración correcta. GRANT SELECT sobre catálogo solo; prueba movimiento denegado desde cuenta limitada; no se certifica restauración de servidor completo.

**Rectificación:** si obtienes otra salida, revisa primero sesión y datos, luego cada condición o paso por separado. Guarda resultado corregido y causa concreta. Una simulación se registra como tal.

