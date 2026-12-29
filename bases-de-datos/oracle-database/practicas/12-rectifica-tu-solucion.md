# 12 · Rectifica tu solución

[Regresa al enunciado](../capitulos/12-excepciones-registros-de-error-y-paquetes.md)

Expectativas razonadas, no salidas del motor.

## Fácil

Cambia filas a 10/0,11/30,11/40 y objetivo 10,11,12. Salidas 0, Coincidencia ambigua, Sin coincidencia. Si 0 aparece como ausencia, separa cardinalidad del valor. Reintenta 13/0 añadido.

## Intermedia

20=5,21=0,22=ambiguo,23=ausente. Registro mínimo: operación consulta-pedido, código de error, hora e ID ficticio 22; sin saldo ni texto sensible. Si 22 se etiqueta como ausencia, distinguimos TOO_MANY_ROWS de NO_DATA_FOUND. Repite con ID 24/0 y 25/ausente.

## Difícil

Especificación: FUNCTION cupos(id NUMBER) RETURN NUMBER; PROCEDURE mostrar(cupos NUMBER); el cuerpo aplica SELECT INTO, devuelve número si hay una, informa explícitamente ausencia/duplicado según contrato (o propaga excepciones al llamador), y no oculta otras excepciones. 31→0;32→ambiguo;33→ausencia. RAISE propaga lo desconocido. DBMS_OUTPUT no persiste. Reintento 34/2,35 ausente: 2 frente a ausencia.

## Recuperación después del intervalo

24 h: 0 y NO_DATA_FOUND. 7 días: TOO_MANY_ROWS, 0, NO_DATA_FOUND. 30 días: caso normal cero y ausencia no se distinguen, prueba duplicidad y otro error; registra código/contexto mínimo, no el saldo.

## Contraprueba de diseño

[Verificador de diseño compartido 11–12](verificar_11_12.py): 19 aserciones reproducibles en Python, sin motor.

Clasificación por cardinalidad: 1 fila con 0 se mantiene, 0 filas ausencia, 2 filas ambigüedad. Mutante que convierte duplicado o ausencia en cero falla con IDs 32,33; el que trata todas las excepciones como ausencia falla con dos coincidencias. Oracle no ejecutado.

[Regresa al enunciado](../capitulos/12-excepciones-registros-de-error-y-paquetes.md)
