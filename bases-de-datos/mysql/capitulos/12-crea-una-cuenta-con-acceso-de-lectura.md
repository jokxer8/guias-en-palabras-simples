# 12 · Crea una cuenta con acceso de lectura

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

La cafetería quiere que una persona consulte el catálogo sin conceder acceso al resto de la base. No basta con crear una cuenta: hay que limitar lo que puede leer y proteger el canal de conexión.

### Antes de escribir

`CREATE USER` crea una cuenta en el motor; `'lector'@'localhost'` combina nombre de cuenta y origen. El signo @ separa ambos. `IDENTIFIED BY RANDOM PASSWORD` solicita generar una contraseña aleatoria; el resultado debe mantenerse privado y no guardarse en evidencias. `REQUIRE SSL` exige conexión cifrada; no comprueba por sí solo la identidad del servidor. `GRANT SELECT ON base.tabla TO cuenta` permite exclusivamente consultar ese objeto (el punto separa base y tabla). `SHOW GRANTS FOR` muestra los permisos. En terminal, `--protocol=TCP` selecciona la conexión de red local, `-h` el nombre del servidor, `-u` el usuario, `-p` pide la contraseña y `--ssl-mode=VERIFY_IDENTITY` comprueba el certificado y el nombre; `--ssl-ca` señala el certificado de la autoridad de confianza. El signo = en las opciones asigna su valor.

![Cuenta autorizada → SELECT exacto → Comprueba acceso](../assets/12-recorrido.svg)

## Recupera y prepara

Recuerda base, tabla y diferencia entre lectura y cambio. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. GRANT SELECT ON base.tabla TO cuenta limita lectura al objeto; REQUIRE SSL exige transporte cifrado pero no verifica solo identidad; SHOW GRANTS muestra concesiones.

**Predice antes de ejecutar:** Una cuenta de informes puede consultar inventario interno si solo tiene permiso de catálogo? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

## Ensayo guiado

La cafetería crea una segunda cuenta de informes para otra tabla autorizada del mismo laboratorio. Diseña en papel el permiso SELECT específico y dos comprobaciones: una que deba pasar y otra que deba ser denegada. No reutilices contraseñas.

### Investiga y modifica

Diseña un segundo rol de lectura sin otorgar permiso global; no reutilices contraseña. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Caso de papel: base cafeteria_lab_permiso con catalogo, pedidos_internos y tabla facturas autorizada para otro lector.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Describe el permiso mínimo para catálogo y prueba positiva. |
| Intermedia | Diseña segunda cuenta que pueda leer facturas pero no pedidos_internos. |
| Difícil | Define pruebas positivas y negativas desde sesiones no administradoras, verificación de TLS y evidencia sin contraseñas. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Diseño catalogo_publico, pedidos_internos, facturas: cuenta lector_catalogo solo catálogo.
- **7 días:** Diseña lector_facturas independiente; qué consultas autorizarías a cada uno?
- **30 días:** Si lector_catalogo puede acceder a pedidos_internos, revisa privilegios heredados sin ampliarlos. Define prueba negativa y TLS.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental de MySQL 8.4; la ejecución en servidor de laboratorio y la prueba de acceso quedan pendientes.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/create-user.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/grant.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](11-respalda-y-restaura-una-copia.md)

**Siguiente, después de practicar:** [Capítulo 13](13-practica-facil-organiza-el-catalogo.md).
