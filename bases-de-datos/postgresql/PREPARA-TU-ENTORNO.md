# Preparación desde cero · PostgreSQL

[Portada](README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Imagina que necesitas aprender a consultar un pequeño inventario de aula. No hace falta disponer hoy de un servidor personal para entender las instrucciones. Primero distingue las piezas: psql es el cliente; PostgreSQL es el servidor. La sesión se conecta a una base y adopta un rol. Un rol define identidad y permisos; no deduzcas permiso de escritura solo por el nombre.

## 1. Dos maneras de empezar

| Modalidad | Qué necesitas y qué puedes comprobar | Qué queda pendiente |
|---|---|---|
| Conceptual | Una hoja de papel o editor de texto y los conjuntos ficticios suministrados. Dibuja tablas o fichas, predice resultados, explica cada consulta y anota los límites. | Conexión, comportamiento del motor, errores, acceso, rendimiento y restauración reales. |
| Laboratorio | Cliente compatible (psql) y motor de prueba ya disponible, cuenta autorizada y espacio desechable separado de producción. | Las pruebas no realizadas o que requieren otro privilegio/entorno. |

No necesitas comprar, instalar ni tocar infraestructura para la modalidad conceptual. Si quieres usar un laboratorio y no tienes cliente o servidor, pide el acceso preparado a quien lo administra o consulta la [documentación oficial](https://www.postgresql.org/docs/current/app-psql.html) para decidir con autorización. Los pasos de instalación dependen de sistema, edición y versión; esta guía no autoriza instalaciones ni cambios de red.

## 2. Reconoce el entorno

La terminal acepta comandos del sistema. El cliente de base de datos acepta sus propias instrucciones. Abre una terminal de práctica solo si dispones del cliente y confirma su versión o disponibilidad:

```text
psql --version
```

Si no se reconoce el comando, revisa si el cliente ya está disponible o si utilizas una interfaz gráfica aprobada; no descargues programas al azar ni cambies PATH, permisos o firewall. Que el cliente responda no significa que el servidor esté activo.

Antes de conectarte solicita el host, puerto, base/servicio y usuario de laboratorio y confirma con el responsable qué objetos son desechables. Los nombres que aparecen aquí son ejemplos, no credenciales reales. No escribas claves en comandos, documentos ni capturas. No debilites TLS o autenticación.

Ejemplo de apertura exclusivamente si coincide con los datos autorizados:

```text
psql -h localhost -U alumno_lab -d aula_lab -W
```

Dentro del cliente, lee el contexto, sin escribir datos:

```text
\conninfo
SELECT current_database(), current_user;
```

El primer dato describe la conexión desde el cliente; la consulta muestra base y rol efectivo. Si no coincide con el laboratorio, cierra la sesión.

Si falla la conexión o autenticación, conserva el mensaje sin secretos y pide al responsable verificar el acceso; no pruebes otras credenciales. Si una guía necesita crear objetos, roles o restaurar, utiliza un laboratorio vacío específico; si no tienes esos permisos, resuelve el diseño documental y registra «ejecución pendiente».

## 3. Comprueba que estás listo para el capítulo 01

Ficha ficticia LAB: base aula_lab, rol lector_lab; segunda ficha biblioteca_lab, rol alumno_lab. En papel distingue qué dato pedirías a psql y al servidor.

Antes de seguir, explica con tus palabras la diferencia entre cliente y servidor, dónde se escriben órdenes, cómo reconocer una conexión equivocada y qué evidencia puedes obtener en tu modalidad. Solo en laboratorio, registra versión/contexto observado, sin contraseñas. Si lo haces en papel, marca predicción y resultado documentado, no una salida ejecutada.

[Comienza el primer capítulo](capitulos/01-ubicate-en-una-sesion-de-psql.md).
