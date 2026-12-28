# 09 · Rectifica tu solución

[Regresa al enunciado](../capitulos/09-decisiones-bucles-y-colecciones.md)

Modelos razonados: resultados esperados, no salidas ejecutadas del motor. No uses datos reales.

## Fácil

Modelo:
```sql
DECLARE
    piezas NUMBER := 4;
BEGIN
    IF piezas >= 5 THEN
        DBMS_OUTPUT.PUT_LINE('admitida');
    ELSE
        DBMS_OUTPUT.PUT_LINE('no admitida');
    END IF;
END;
/
```
Cambia solo el 4 a 5 y 7 para las otras pruebas. Salidas no admitida, admitida, admitida; > excluiría 5. Reintenta con 6.

## Intermedia

Modelo:
```sql
DECLARE
    TYPE lista IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
    cajas lista;
    total NUMBER := 0;
BEGIN
    cajas(1):=1; cajas(2):=3; cajas(3):=5; cajas(4):=3;
    FOR i IN 1..4 LOOP
        IF cajas(i) >= 3 THEN
            total := total + cajas(i);
        END IF;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(total);
END;
/
```
Acumulado 0,3,8,11. Si termina en 8, revisa si truncaste el bucle o eliminaste repetidos; ambos 3 corresponden a cajas distintas. Otra implementación puede usar cuatro IF, pero no demuestra el bucle solicitado.

## Difícil

Modelo:
```sql
DECLARE
    TYPE lista IS TABLE OF NUMBER INDEX BY PLS_INTEGER;
    pedidos lista;
    cuenta NUMBER := 0;
    total NUMBER := 0;
BEGIN
    pedidos(1):=6; pedidos(2):=2; pedidos(3):=4; pedidos(4):=8;
    FOR i IN 1..4 LOOP
        IF pedidos(i) >= 4 THEN
            IF pedidos(i) <= 6 THEN
                cuenta := cuenta + 1;
                total := total + pedidos(i);
            END IF;
        END IF;
    END LOOP;
    DBMS_OUTPUT.PUT_LINE(cuenta);
    DBMS_OUTPUT.PUT_LINE(total);
END;
/
```
Trazas cuenta/total 1/6,1/6,2/10,2/10; con segundo pedido 5: 1/6,2/11,3/15,3/15. Si sale 2/10 también en el segundo caso, posiblemente solo admitiste extremos (4 o 6). Reintenta con 3,5,6,7: cuenta 2, total 11.

## Recuperación después del intervalo

24 h: 2 no,3 sí,6 sí. 7 días: total 9, porque 4 y5 cumplen. 30 días: 1 inferior no, 2 sí,3 sí,4 sí,7 superior no; 3 pedidos, suma 9. Si omites el filtro máximo, obtienes 4 pedidos y suma 16.

## Contraprueba de diseño

Traza manual. El primer caso difícil contiene igualdad 4 y 6, inferior 2 y superior 8. La segunda corrida agrega interior 5: una regla equivocada que acepta solo extremos produce 2/10 en ambas, mientras se espera 3/15 en segunda. Separa cuenta de suma y verifica repetición válida en intermedia. Ejecución Oracle pendiente.

[Regresa al enunciado](../capitulos/09-decisiones-bucles-y-colecciones.md)
