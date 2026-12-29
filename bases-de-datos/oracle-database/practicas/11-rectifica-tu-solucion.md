# 11 · Rectifica tu solución

[Regresa al enunciado](../capitulos/11-cursores-y-procesamiento-por-lotes.md)

Expectativas razonadas, no salidas del motor.

## Fácil

Cursor del ejemplo con filas (8,0),(6,3),(7,1): condición unidades >=1, ORDER BY id, salida 6,7. Si >1, se pierde 7. Reintenta añadiendo 9/1.

## Intermedia

Usa el segundo bloque del ejemplo con SELECT 9,4,5,2 y WHERE id>=4. COUNT=3 y luego 4,5,9. Con >15 COUNT=0 y ninguna iteración. El valor 0 representa número de filas, no un ID. Reintenta >=5: 5,9.

## Difícil

Tabla final 10/8,11/5,12/9. Un plan de FORALL usa dos colecciones alineadas: ids=(10,12), valores=(8,9); DML conceptual UPDATE tabla SET unidades=valores(i) WHERE id=ids(i). No ejecutarlo aquí ni omitir WHERE. Un UPDATE uniforme no satisface valores distintos. Revisa fila intacta y las dos modificadas; el lote no confirma automáticamente. Repite diseño con 10/2 y 12/7.

## Recuperación después del intervalo

24 h: IDs 2,3. 7 días: colección [12], COUNT 1; después vacía, COUNT 0. 30 días: sí, con WHERE que selecciona solo IDs 1 y3, no FORALL obligatorio; 2 sigue 5.

## Contraprueba de diseño

[Verificador de diseño compartido 11–12](verificar_11_12.py): 19 aserciones reproducibles en Python, sin motor.

Traza: predicción 6,7 frente a mutante >1 que deja solo 6; colección 4,5,9, mutante que omite COUNT y accede primero en vacío falla en el caso >15. Lote incorrecto sin selección cambia 11. Contraprueba conceptual; Oracle no ejecutado.

[Regresa al enunciado](../capitulos/11-cursores-y-procesamiento-por-lotes.md)
