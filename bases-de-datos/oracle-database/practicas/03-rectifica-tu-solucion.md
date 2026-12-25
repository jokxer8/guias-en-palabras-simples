# 03 · Rectifica tu solución

[Volver al capítulo](../capitulos/03-fechas-texto-y-null.md)

```sql
SELECT TO_CHAR(DATE '2027-01-28' + 3, 'YYYY-MM-DD') AS dia,
       'Taller' || ' tarde' AS actividad,
       NVL(CAST(NULL AS VARCHAR2(20)), 'Por confirmar') AS aula
FROM DUAL;
```

Esperamos 2027-01-31, Taller tarde y Por confirmar. Sustituye CAST(NULL AS VARCHAR2(20)) por 'Aula norte'; ahora la columna aula muestra Aula norte. Fecha y actividad no cambian.

Resultados esperados; ejecución pendiente.
