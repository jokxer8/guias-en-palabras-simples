# 18 · Rectifica tu solución

[Regresa al enunciado](../capitulos/18-practica-intermedia-reglas-y-plsql.md)

Estas respuestas son expectativas de diseño, no resultados del motor.

## Fácil

```sql
SET SERVEROUTPUT ON
DECLARE
  FUNCTION cuota(n IN NUMBER) RETURN NUMBER IS
  BEGIN
    IF n IS NULL OR n < 0 THEN RETURN -1; END IF;
    IF n < 4 THEN RETURN n * 12 + 8; END IF;
    RETURN n * 12;
  END cuota;
BEGIN
  DBMS_OUTPUT.PUT_LINE(cuota(-2));
  DBMS_OUTPUT.PUT_LINE(cuota(0));
  DBMS_OUTPUT.PUT_LINE(cuota(3));
  DBMS_OUTPUT.PUT_LINE(cuota(4));
  DBMS_OUTPUT.PUT_LINE(cuota(5));
  DBMS_OUTPUT.PUT_LINE(cuota(NULL));
END;
/
```

Salidas -1,8,44,48,60,-1. Con <=4, 4 da 56. Reintento: n=1 devuelve 20.

## Intermedia

```sql
SET SERVEROUTPUT ON
DECLARE
    saldo NUMBER;
    objetivo NUMBER := 1;
BEGIN
    SELECT valor INTO saldo FROM (
        SELECT 1 id, 0 valor FROM dual
        UNION ALL SELECT 2, 12 FROM dual
        UNION ALL SELECT 2, 13 FROM dual
    ) WHERE id = objetivo;
    DBMS_OUTPUT.PUT_LINE(saldo);
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('Sin coincidencia');
    WHEN TOO_MANY_ROWS THEN
        DBMS_OUTPUT.PUT_LINE('Ambiguo');
END;
/
```

Objetivo 1 imprime 0, 3 Sin coincidencia, 2 Ambiguo. Cambiar a MAX escondería duplicado. Reintento: añadir 3/7 convierte ausencia en 7.

## Difícil

11 duplicado, 12 valor negativo. Rechaza lote, ninguna fila nueva confirmada, 11/2 permanece. Si se inserta 10 y se confirma antes de revisar el resto, no puedes deshacerlo con rollback posterior; corrige validando todo antes de confirmar. Reintento: sustituye 11 por 14 y -3 por 3: lote aceptable con 10,14,12,13.

## Recuperación después del intervalo

- 44,48,-1.
- 5:0,6:ambiguo,7:sin coincidencia.
- Duplicado 8, rechaza todo y conserva 8/2; no confirma 9.

## Contraprueba de diseño

[Verificador de datos y decisiones](verificar_17_18.py), modelo independiente; no ejecuta el motor ni prueba permisos reales.
