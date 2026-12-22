# 12 · Separa roles, privacidad y operación

[Inicio](../README.md) · [← Anterior](11-comprueba-una-copia-antes-de-restaurar.md) · [Índice](README.md) · [Siguiente →](13-practica-facil-consulta-el-catalogo.md)

En un taller, Compras necesita el código y precio de una pieza, no las notas internas de contabilidad. No basta con esconder esas notas en una pantalla: el acceso debe limitarse en la base de datos.

## Antes de escribir

Un usuario identifica a una persona o aplicación dentro de una base. Un rol agrupa permisos. Una vista almacena una consulta que presenta las columnas y filas elegidas; no es necesariamente una copia de los datos. `CREATE VIEW` define esa consulta; `AS` introduce su definición. `SELECT` elige columnas y `FROM` identifica la tabla. `dbo.` es un esquema, el punto separa el nombre del esquema y el objeto, y las comas separan columnas. Para administrar permisos necesitas autorización y una base de laboratorio. La prueba de acceso debe hacerse con una cuenta de prueba no administradora y sin otros permisos más amplios.

## ¿Por qué?

Un permiso demasiado amplio puede exponer información no necesaria aunque una aplicación la oculte.

## ¿Para qué?

Para definir una vista mínima y una prueba positiva y negativa de acceso.

## ¿Cómo?

![Identifica la necesidad → Limita columnas y acceso → Verifica sí y no](../assets/12-separa-roles-privacidad-y-operacion.svg)

En SSMS, con autorización, usa una base de laboratorio que contenga una tabla ficticia `dbo.piezas_privacidad` con columnas `codigo`, `precio` y `nota_interna`. Ejecuta la definición como lote independiente y solo si no existe ya esa vista.

```sql
CREATE VIEW dbo.catalogo_compras AS
SELECT codigo, precio FROM dbo.piezas_privacidad;
```

En el laboratorio, un administrador puede asignar al rol específico de compras permiso SELECT sobre la vista, sin otorgar acceso adicional a la tabla. Verifica que vista y tabla compartan propietario para el caso habitual de la cadena de propiedad. Desde una sesión separada con un usuario que solo pertenezca al rol limitado, prueba:

```sql
SELECT codigo, precio FROM dbo.catalogo_compras;
SELECT codigo, precio, nota_interna FROM dbo.piezas_privacidad;
```

La primera consulta debe mostrar código y precio; la segunda debe ser rechazada. Si ambas funcionan, revisa roles y permisos efectivos con el administrador. No uses una cuenta propietaria o administradora para comprobar la restricción. Los permisos limitan acceso, no sustituyen cifrado, auditoría ni respaldo; ocultar parte de un texto con enmascaramiento tampoco es un control de acceso por sí solo. Registra resultados sin copiar datos sensibles.

## ¿Cuándo usarlo?

Cuando una función necesita solo una parte de los datos y debes demostrar que se mantuvo el mínimo acceso.

## Práctica

Un rol de almacén necesita código y existencias, no precios de compra. Diseña qué columnas tendría su vista y las dos pruebas de acceso. No modifiques roles ni esquemas de producción.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[Roles de base de datos](https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/database-level-roles) · [Permisos de objeto](https://learn.microsoft.com/en-us/sql/t-sql/statements/grant-object-permissions-transact-sql) · [Enmascaramiento](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/) (67–69,74,76,91–92,94,96,100–104,106,108,110 como panorama según edición).

[← Anterior](11-comprueba-una-copia-antes-de-restaurar.md) · [Índice](README.md) · [Siguiente →](13-practica-facil-consulta-el-catalogo.md)
