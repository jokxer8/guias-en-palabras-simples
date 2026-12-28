# 10 · Rectifica tu solución

[Regresa al enunciado](../capitulos/10-procedimientos-y-funciones.md)

Modelos razonados: resultados esperados, no salidas ejecutadas del motor. No uses datos reales.

## Fácil

Modelo:
```sql
DECLARE
    FUNCTION costo(c IN NUMBER) RETURN NUMBER IS
    BEGIN
        RETURN c * 8;
    END costo;
BEGIN
    DBMS_OUTPUT.PUT_LINE(costo(1)+2);
    DBMS_OUTPUT.PUT_LINE(costo(4)+2);
    DBMS_OUTPUT.PUT_LINE(costo(6)+2);
END;
/
```
10,34,50. Si la rutina imprime pero no retorna, no se podrá sumar 2 al valor; devuelve el resultado con RETURN y prueba otra cantidad (2, salida 18).

## Intermedia

Modelo:
```sql
DECLARE
    FUNCTION precio(p IN NUMBER) RETURN NUMBER IS
    BEGIN
        IF p < 4 THEN
            RETURN p * 15 + 10;
        END IF;
        RETURN p * 15;
    END precio;
    PROCEDURE mostrar(p IN NUMBER) IS
    BEGIN
        DBMS_OUTPUT.PUT_LINE(p);
    END mostrar;
BEGIN
    mostrar(precio(3));
    mostrar(precio(4));
    mostrar(precio(7));
END;
/
```
55,60,105. La llamada interior precio devuelve valor y mostrar lo recibe (se evalúa primero la expresión entre paréntesis). Es igualmente válido asignar primero a variable precio_calculado declarada antes de las rutinas. Si 4 da 70, usa < en lugar de <= y reintenta con 5 (75).

## Difícil

Modelo:
```sql
DECLARE
    FUNCTION pago(c IN NUMBER) RETURN NUMBER IS
    BEGIN
        IF c >= 40 THEN
            RETURN c - 12;
        END IF;
        RETURN c;
    END pago;
    PROCEDURE mostrar(p IN NUMBER) IS
    BEGIN
        DBMS_OUTPUT.PUT_LINE(p);
    END mostrar;
BEGIN
    mostrar(pago(35)+5);
    mostrar(pago(40)+5);
    mostrar(pago(58)+5);
    mostrar(pago(35)+5);
END;
/
```
40,33,51,40. Si solo comparas igualdad, 58 da 63; si omites transporte, 35 da 35. Se puede asignar cada resultado a una variable y añadir transporte antes de invocar mostrar. Reintenta 39,40,50,39: 44,33,43,44.

## Recuperación después del intervalo

24 h: 2×7=14; 5×7=35; 14 y 35 son valores retornados. 7 días: costo 20+5=25, 40 sin cargo, 60 sin cargo. 30 días: 23,18,27; el caso 34 permite detectar igualdad exclusiva; repetir 20 prueba independencia (23).

## Contraprueba de diseño

Trazas manuales de cálculo: difícil 40,33,51,40; mutante c=40 exclusivamente produce 40,33,63,40. No demostraría reutilización si solo se prueba 40. El caso repetido verifica contrato de independencia; el fácil verifica retorno componible porque el costo se usa con +2. Ejecución Oracle pendiente.

[Regresa al enunciado](../capitulos/10-procedimientos-y-funciones.md)
