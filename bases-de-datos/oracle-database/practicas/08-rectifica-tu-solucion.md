# 08 · Rectifica tu solución

[← Volver al capítulo](../capitulos/08-bloques-plsql-y-variables.md)

En SQL*Plus, desde el entorno aislado:

```sql
SET SERVEROUTPUT ON
DECLARE
    grupos NUMBER := 4;
    sillas_por_grupo NUMBER := 6;
    reserva NUMBER := 3;
    sillas_grupos NUMBER;
    total NUMBER;
BEGIN
    sillas_grupos := grupos * sillas_por_grupo;
    total := sillas_grupos + reserva;
    DBMS_OUTPUT.PUT_LINE('Grupos: ' || TO_CHAR(sillas_grupos));
    DBMS_OUTPUT.PUT_LINE('Total: ' || TO_CHAR(total));
END;
/
```

Salida esperada: Grupos: 24 y Total: 27. Con grupos NUMBER := 2, espera 12 y 15. Las variables son locales y no se crean objetos persistentes.
