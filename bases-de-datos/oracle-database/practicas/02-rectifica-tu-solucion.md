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
