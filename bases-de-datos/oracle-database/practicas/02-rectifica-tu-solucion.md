# Rectifica tu solución · Primera consulta: DUAL y tipos

[Volver al capítulo](../capitulos/02-consulta-inicial-dual-y-tipos.md) · [Pistas](02-pistas.md)

```sql
SELECT CAST(5 * 75 AS NUMBER(8,2)) AS importe,
       CAST('Visitas' AS VARCHAR2(20)) AS actividad
FROM DUAL;
```

Una fila: importe 375, actividad Visitas. Al cambiar 5 por 2, el importe debe ser 150 y el texto no debe cambiar. La presentación de decimales depende del cliente, no del cálculo.
