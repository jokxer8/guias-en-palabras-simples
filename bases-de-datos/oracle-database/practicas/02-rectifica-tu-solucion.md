# Rectifica tu solución · Primera consulta: DUAL y tipos

[Volver al capítulo](../capitulos/02-consulta-inicial-dual-y-tipos.md) · [Pistas](02-pistas.md)

```sql
SELECT CAST(5 * 75 AS NUMBER(8,2)) AS importe,
       CAST('Visitas' AS VARCHAR2(20)) AS actividad
FROM DUAL;
```

Una fila: importe 375, actividad Visitas. Al cambiar 5 por 2, el importe debe ser 150 y el texto no debe cambiar. La presentación de decimales depende del cliente, no del cálculo.


## Rectificación de los tres retos 3.0

120; 150 y 225; 100 y 0. SELECT FROM DUAL no escribe datos; representación decimal depende del cliente.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/02-consulta-inicial-dual-y-tipos.md)

## Diagnóstico de la regla y repetición breve

SELECT FROM DUAL devuelve una fila sin crear tabla; CAST NUMBER y VARCHAR2 mantienen tipos; alias no cambia valor.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
SELECT 4*30 AS total FROM DUAL;
SELECT 2*75 AS total,'Visitas' AS actividad FROM DUAL;
SELECT 3*75 AS total,'Visitas' AS actividad FROM DUAL;
SELECT CAST(5*20 AS NUMBER(8,2)) AS subtotal, CAST('Lectura' AS VARCHAR2(20)) AS actividad FROM DUAL;
SELECT CAST(0*20 AS NUMBER(8,2)) AS subtotal, CAST('Lectura' AS VARCHAR2(20)) AS actividad FROM DUAL;
~~~

Fácil 120. Media 150→225 y texto Visitas idéntico. Difícil 100→0 y texto Lectura, ambos valores numéricos; cada SELECT desde DUAL devuelve una fila sin escribir. No conviertas cero en texto ni NULL; los detalles de presentación de decimales varían con cliente.
