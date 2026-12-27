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

## Diagnóstico de la regla y repetición breve

DATE + número suma días; TO_CHAR fecha con YYYY-MM-DD; NVL sustituye ausencia en resultado, no cambia origen. dos barras verticales concatenan.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
SELECT TO_CHAR(DATE '2027-01-30'+2,'YYYY-MM-DD') AS fecha FROM DUAL;
SELECT TO_CHAR(DATE '2027-02-27'+3,'YYYY-MM-DD') AS fecha,NVL('B2','sin aula') AS aula FROM DUAL;
SELECT TO_CHAR(DATE '2027-12-31'+1,'YYYY-MM-DD') AS fecha,'Actividad: ' || 'Danza' AS actividad,CAST(NULL AS VARCHAR2(20)) AS aula FROM DUAL;
SELECT TO_CHAR(DATE '2027-12-31'+1,'YYYY-MM-DD') AS fecha,'Actividad: ' || 'Danza' AS actividad,NVL(CAST(NULL AS VARCHAR2(20)),'sin aula') AS aula FROM DUAL;
~~~

Fechas esperadas 2027-02-01, 2027-03-02, 2028-01-01 en los dos últimos. El aula pasa de NULL a 'sin aula' solo en resultado y la etiqueta Danza no cambia. Si sumas días al texto ya formateado, podrías provocar conversión implícita; opera DATE y formatea después.
