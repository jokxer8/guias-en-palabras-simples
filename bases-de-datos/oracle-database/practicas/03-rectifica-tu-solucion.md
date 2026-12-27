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


## Rectificación de los tres retos 3.0

2027-02-01 y 2027-03-02; último 2028-01-01. NVL elige alternativa solo cuando primer valor es NULL, los otros campos permanecen.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/03-fechas-texto-y-null.md)
