# Rectifica tu solución · Instancia, servicio, esquema y conexión

[Volver al capítulo](../capitulos/01-instancia-servicio-esquema-y-conexion.md) · [Pistas](01-pistas.md)

```sql
SELECT SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AS esquema,
       SYS_CONTEXT('USERENV', 'SERVICE_NAME') AS servicio
FROM DUAL;
```

Se espera una fila con dos columnas; esquema organiza objetos, servicio identifica el destino lógico de acceso. Los valores dependen de cada sesión. No publiques nombres internos de conexión; una anotación local basta.
