# 12 · Crea una cuenta con acceso de lectura

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

La cafetería quiere que una persona consulte el catálogo sin conceder acceso al resto de la base. No basta con crear una cuenta: hay que limitar lo que puede leer y proteger el canal de conexión.

### Antes de escribir

`CREATE USER` crea una cuenta en el motor; `'lector'@'localhost'` combina nombre de cuenta y origen. El signo @ separa ambos. `IDENTIFIED BY RANDOM PASSWORD` solicita generar una contraseña aleatoria; el resultado debe mantenerse privado y no guardarse en evidencias. `REQUIRE SSL` exige conexión cifrada; no comprueba por sí solo la identidad del servidor. `GRANT SELECT ON base.tabla TO cuenta` permite exclusivamente consultar ese objeto (el punto separa base y tabla). `SHOW GRANTS FOR` muestra los permisos. En terminal, `--protocol=TCP` selecciona la conexión de red local, `-h` el nombre del servidor, `-u` el usuario, `-p` pide la contraseña y `--ssl-mode=VERIFY_IDENTITY` comprueba el certificado y el nombre; `--ssl-ca` señala el certificado de la autoridad de confianza. El signo = en las opciones asigna su valor.

![Cuenta autorizada → SELECT exacto → Comprueba acceso](../assets/12-recorrido.svg)

## ¿Por qué?

Una cuenta con permisos mínimos reduce el impacto de errores y mantiene separadas las tareas.

## ¿Para qué?

Crear una identidad de lectura para una tabla ficticia y distinguir el permiso de conexión del permiso de consulta.

## ¿Cómo?

Trabaja en un servidor MySQL 8.4 de laboratorio, aislado, con autorización de administrador y TLS válido para localhost. Si no tienes ese entorno, haz solo la lectura del ejemplo. Usa una base nueva y cuenta que no exista. Ejecuta en el cliente SQL como administrador autorizado; no compartas la contraseña generada.

```sql
CREATE DATABASE guia_permiso_lab;
USE guia_permiso_lab;
CREATE TABLE catalogo(id INT, nombre VARCHAR(40));
INSERT INTO catalogo VALUES (1,'Té'),(2,'Café');
CREATE TABLE inventario_interno(id INT);
CREATE USER 'lector_guia'@'localhost' IDENTIFIED BY RANDOM PASSWORD REQUIRE SSL;
GRANT SELECT ON guia_permiso_lab.catalogo TO 'lector_guia'@'localhost';
SHOW GRANTS FOR 'lector_guia'@'localhost';
```

Espera un permiso SELECT sobre guia_permiso_lab.catalogo, no permisos globales de administración ni escritura. En otra terminal local, con el archivo CA real del laboratorio, ejecuta `mysql --protocol=TCP -h localhost -u lector_guia -p --ssl-mode=VERIFY_IDENTITY --ssl-ca=ca-lab.pem`. No debilites TLS si falla; revisa confianza, nombre y entorno. En esa sesión prueba `SELECT nombre FROM guia_permiso_lab.catalogo ORDER BY id;`, que debería devolver Té y Café. `SELECT id FROM guia_permiso_lab.inventario_interno;` debería ser denegada. No ejecutes cambios ni pruebas contra datos ajenos.

## ¿Cuándo usarlo?

En aplicaciones de informes que requieren leer únicamente ciertos objetos. Una administración o recuperación de cuenta se realiza por el responsable autorizado; no se ensayan bypass.

## Practica y comprueba

La cafetería crea una segunda cuenta de informes para otra tabla autorizada del mismo laboratorio. Diseña en papel el permiso SELECT específico y dos comprobaciones: una que deba pasar y otra que deba ser denegada. No reutilices contraseñas.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Validación:** Revisión documental de MySQL 8.4; la ejecución en servidor de laboratorio y la prueba de acceso quedan pendientes.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/create-user.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/grant.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](11-respalda-y-restaura-una-copia.md) · [Siguiente tema en el Plan Maestro →](../PLAN-MAESTRO.md)
