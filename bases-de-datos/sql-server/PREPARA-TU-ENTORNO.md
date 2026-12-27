# Preparación desde cero · SQL Server

[Portada](README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Imagina que necesitas aprender a consultar un pequeño inventario de aula. No hace falta disponer hoy de un servidor personal para entender las instrucciones. Primero distingue las piezas: la instancia de SQL Server aloja bases; SSMS o sqlcmd permiten abrir una conexión. La base activa puede diferir de la esperada; master no es tu base de práctica.

## 1. Dos maneras de empezar

| Modalidad | Qué necesitas y qué puedes comprobar | Qué queda pendiente |
|---|---|---|
| Conceptual | Una hoja de papel o editor de texto y los conjuntos ficticios suministrados. Dibuja tablas o fichas, predice resultados, explica cada consulta y anota los límites. | Conexión, comportamiento del motor, errores, acceso, rendimiento y restauración reales. |
| Laboratorio | Cliente compatible (SSMS o sqlcmd) y motor de prueba ya disponible, cuenta autorizada y espacio desechable separado de producción. | Las pruebas no realizadas o que requieren otro privilegio/entorno. |

No necesitas comprar, instalar ni tocar infraestructura para la modalidad conceptual. Si quieres usar un laboratorio y no tienes cliente o servidor, pide el acceso preparado a quien lo administra o consulta la [documentación oficial](https://learn.microsoft.com/es-es/sql/ssms/connect-query-sql-server) para decidir con autorización. Los pasos de instalación dependen de sistema, edición y versión; esta guía no autoriza instalaciones ni cambios de red.

## 2. Reconoce el entorno

La terminal acepta comandos del sistema. El cliente de base de datos acepta sus propias instrucciones. Abre una terminal de práctica solo si dispones del cliente y confirma su versión o disponibilidad:

```text
sqlcmd -? (si existe) o Ayuda → Acerca de en SSMS
```

Si no se reconoce el comando, revisa si el cliente ya está disponible o si utilizas una interfaz gráfica aprobada; no descargues programas al azar ni cambies PATH, permisos o firewall. Que el cliente responda no significa que el servidor esté activo.

Antes de conectarte solicita el host, puerto, base/servicio y usuario de laboratorio y confirma con el responsable qué objetos son desechables. Los nombres que aparecen aquí son ejemplos, no credenciales reales. No escribas claves en comandos, documentos ni capturas. No debilites TLS o autenticación.

Ejemplo de apertura exclusivamente si coincide con los datos autorizados:

```text
En SSMS: Conectar → Motor de base de datos → servidor e identidad aprobados por el laboratorio; escoge base de práctica. No aceptes advertencias de cifrado a ciegas.
```

Dentro del cliente, lee el contexto, sin escribir datos:

```text
SELECT SERVERPROPERTY('ProductVersion'), DB_NAME();
```

La versión corresponde a la instancia y DB_NAME() indica base activa. No escribas en master ni uses administrador para ejercicios de lectura.

Si falla la conexión o autenticación, conserva el mensaje sin secretos y pide al responsable verificar el acceso; no pruebes otras credenciales. Si una guía necesita crear objetos, roles o restaurar, utiliza un laboratorio vacío específico; si no tienes esos permisos, resuelve el diseño documental y registra «ejecución pendiente».

## 3. Comprueba que estás listo para el capítulo 01

Ficha A instancia LAB, base taller_lab; B misma instancia, base inventario_lab; C base master. Explica dónde puedes trabajar y por qué.

Antes de seguir, explica con tus palabras la diferencia entre cliente y servidor, dónde se escriben órdenes, cómo reconocer una conexión equivocada y qué evidencia puedes obtener en tu modalidad. Solo en laboratorio, registra versión/contexto observado, sin contraseñas. Si lo haces en papel, marca predicción y resultado documentado, no una salida ejecutada.

[Comienza el primer capítulo](capitulos/01-distingue-instancia-y-base.md).
