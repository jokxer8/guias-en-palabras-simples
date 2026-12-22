# 11 · Comprueba una copia antes de restaurar

[Inicio](../README.md) · [← Anterior](10-agrupa-cambios-con-una-transaccion.md) · [Índice](README.md) · [Siguiente →](12-separa-roles-privacidad-y-operacion.md)

Una copia de una base de prueba puede parecer correcta aunque no sepamos todavía si se recuperan sus datos. Usaremos dos comprobaciones que no restauran ni reemplazan una base.

## Antes de escribir

En SSMS abre una consulta conectada a una instancia de laboratorio. Prepara previamente una base ficticia llamada `GuiasCopia11` y una carpeta para respaldos que el servicio de SQL Server pueda escribir y leer. `BACKUP DATABASE` crea una copia, `TO DISK = N'…'` indica la ruta vista por el servidor; `N` conserva texto Unicode y las comillas simples encierran la ruta. `WITH COPY_ONLY` evita alterar la base de una futura copia diferencial y `CHECKSUM` solicita comprobaciones de integridad. La coma separa estas opciones. `RESTORE VERIFYONLY` verifica la copia sin restaurar; `RESTORE FILELISTONLY` muestra los archivos lógicos que contiene. Cambia la ruta de ejemplo por una ruta nueva y no reutilices un archivo existente.

## ¿Por qué?

Ver una copia en la carpeta no dice si el motor puede leerla.

## ¿Para qué?

Para distinguir un archivo verificable de una base cuya recuperación ha sido probada.

## ¿Cómo?

![Haz la copia → Verifica el archivo → Prueba en un destino nuevo](../assets/11-comprueba-una-copia-antes-de-restaurar.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
BACKUP DATABASE GuiasCopia11
TO DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak'
WITH COPY_ONLY, CHECKSUM;
RESTORE VERIFYONLY
FROM DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak'
WITH CHECKSUM;
RESTORE FILELISTONLY
FROM DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak';
```

Si la verificación pasa, anota el mensaje y los nombres de los archivos lógicos; no declares la recuperación probada. Para confirmarla en laboratorio, el siguiente paso es restaurar con otro nombre y ubicaciones nuevas, sin reemplazar ninguna base, y comparar filas conocidas. Una importación CSV carga filas de intercambio; no sustituye una restauración completa. Un error de ruta puede indicar que la cuenta del servicio no ve esa carpeta, aunque tú sí la veas.

## ¿Cuándo usarlo?

Después de generar una copia y antes de ensayar la recuperación en un destino aislado.

## Práctica

Dos copias verificadas guardan versiones diferentes de una lista de turnos. Define cómo demostrar que recuperaste la versión que incluye el último turno sin tocar el original.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutó en SQL Server; los resultados indicados son los esperados.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/statements/backup-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/): 11,51,64–65,71,75,77,89,95,99,107.

[← Anterior](10-agrupa-cambios-con-una-transaccion.md) · [Índice](README.md) · [Siguiente →](12-separa-roles-privacidad-y-operacion.md)
