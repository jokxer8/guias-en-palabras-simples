# Rectifica evaluaciones acumulativas · mysql

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## Módulo 1

**01–04 · Catálogo de víveres**

VERSION/DATABASE identifican contexto. La consulta LIKE Pan% devuelve IDs 1,4,5; los tres importes iguales, desempata ID. Páginas 1/4 y 5. Precio de Agua es 0, Jugo desconocido; notas anteriores son NULL. ALTER de tabla normal puede implicar confirmación, por eso no se trata como rollback.

**Por qué una respuesta incompleta no debe pasar:** Una búsqueda que interpreta NULL como 0 clasifica erróneamente Jugo; ordenar solo por precio no garantiza empate (tres Pan empatan); si solo se devuelve la primera página, falta Pan dulce. Verifica definición y las cinco notas ausentes después de ALTER.

**Repetición independiente:** Variante: IDs 8/Pan corto/12.50,6/Pan largo/12.50,7/Agua/0,9/Jugo/NULL,10/Pan mini/12.50, en orden descendente al insertar. Repite páginas y añade nota.

[Regresa al módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-disena-y-modifica-una-tabla.md).

## Módulo 2

**05–09 · Taller de bicicletas**

Luisa 2/40, Noé 1/10, Ana 0/0. UTC−04 corresponde al 26 dic 23:30. Consulta preparada enlaza ID: 1 B-1 y 2 sin banco si se usa COALESCE. Revertir UPDATE restaurará el importe inicial si la tabla es transaccional; no usar DDL en el bloque.

**Por qué una respuesta incompleta no debe pasar:** Un filtro en WHERE que excluye clientes sin pedidos pierde Ana. Cortar DATE antes de convertir sitúa erróneamente el instante en 27 dic; convertir a UTC−04 da 26 dic 23:30. COALESCE sustituye banco ausente de 2, no inventa fila 99.

**Repetición independiente:** Variante: clientes 1 Sol,2 Mar,3 Luna; pedidos 1/1/8,2/1/4,3/2/0; hora 2027-01-02 03:59 UTC; ficha 1 banco A1, ficha 2 {}, ID99 ausente. Cambia importe 3 a 6 y revierte.

[Regresa al módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Repasa el capítulo 09](../capitulos/09-reutiliza-consultas-y-lee-json.md).

## Módulo 3

**10–15 · Recuperación de existencias**

Manzana dos movimientos/7, Pera uno/2; total 3/9. mysqldump --single-transaction y mysql hacia otra base. SHOW CREATE TABLE y filas ordenadas coinciden si restauración correcta. GRANT SELECT sobre catálogo solo; prueba movimiento denegado desde cuenta limitada; no se certifica restauración de servidor completo.

**Por qué una respuesta incompleta no debe pasar:** Una restauración que omite Pera y duplica 2 unidades de Manzana podría conservar total; comparación de las filas detecta discrepancia. Si INSERT huérfano se acepta, la restricción falta y no se supera restauración. Comprobar permisos desde administrador no prueba cuenta limitada.

**Repetición independiente:** Variante: productos 1 Té,2 Pan; movimientos 1/1/0,2/2/2,3/1/1, y copia ficticia sin fila 1. Define verificación que detecte omisión y acceso indebido.

[Regresa al módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Repasa el capítulo 15](../capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md).
