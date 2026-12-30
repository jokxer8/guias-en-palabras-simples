# 13 · Autenticación, autorización y TLS

[← Capítulo 12](12-replica-particion-y-disponibilidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-copia-restauracion-y-actualizacion.md)

## Antes de empezar: recupera y anticipa

Una bibliotecaria consulta fichas y un encargado modifica existencias. Ambos necesitan entrar, pero no deben tener el mismo poder. Recupera [lecturas y escrituras](02-inserta-y-consulta-documentos.md), [conexión de una aplicación](11-conecta-una-aplicacion-y-distingue-resultados.md) y [copias](12-replica-particion-y-disponibilidad.md). Hoy distinguiremos tres barreras, sin crear usuarios ni tocar el servidor.

## Las piezas antes de escribir código

- Autenticación comprueba **quién** se conecta, por ejemplo con usuario y contraseña. No anotes contraseñas ni las incluyas en una URL, un comando o una captura.
- Autorización comprueba **qué puede hacer** esa identidad sobre un recurso. Un rol reúne privilegios; un privilegio vincula acciones a un recurso. El rol incorporado `read` permite leer la base asignada; `readWrite` incorpora acciones de escritura, no equivale a administración general. La base de autenticación es donde se identifica al usuario, no necesariamente donde están sus permisos.
- TLS protege el tránsito mediante cifrado y verificación del certificado del servidor. Conserva verificación de nombre y confianza del certificado; no desactives estas comprobaciones para sortear un error. TLS no determina si alguien puede modificar documentos.
- Principio de mínimo privilegio: concede solo las acciones y el recurso necesarios, y prueba tanto una acción permitida como otra denegada. Diferencia conexión rechazada, identidad no validada y operación sin permiso. En esta guía basta un modelo de tres puertas.

## Observa, predice y comprueba

En una base ficticia `aula_lab`, Ana posee `read` y Luis `readWrite`; cada sesión comprueba el certificado. Traza tres solicitudes: Ana consulta, Ana actualiza, Luis actualiza. Luego una sesión de Luis presenta un certificado no confiable. Predice qué puerta detiene cada solicitud y por qué no basta verificar la contraseña.

<details><summary>Resultado esperado y explicación</summary>

Ana consulta: permitida; su actualización: denegada por autorización. Luis actualiza: permitida si identidad comprobada. La sesión de Luis con certificado no confiable no debe continuar; una contraseña correcta no corrige TLS. La práctica no prueba usuarios ni TLS del motor.

</details>

Si una política concede escritura a toda identidad válida, la segunda solicitud pasa indebidamente. Restablece la autorización por acción y vuelve a trazar las tres. Si aparece un error de certificado, detenerse y reconocer el problema es mejor que desactivar la verificación.

<details><summary>Mapa visual después de tu predicción</summary>

![TLS; Identidad; Permiso](../assets/13-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con datos ficticios de cada caso, sin utilizar instalaciones de producción. Entrega predicción, decisiones, traza y evidencia si cuentas con un entorno desechable autorizado. No confundas la traza con ejecución real.

### Fácil

Rosa tiene read en museo_lab y una identidad válida; certificado confiable. Predice consulta e inserción. Aceptación: identifica bloqueo de escritura sin atribuirlo a la identidad.

### Intermedia

Leo tiene readWrite solo en taller_lab; identidad y certificado válidos. Predice escritura en taller_lab y lectura en museo_lab. Aceptación: examina el recurso, no solo el nombre del rol.

### Difícil

Dos sesiones de Eva, con readWrite en inventario_lab: A certificado incorrecto e identidad válida; B certificado válido e identidad inválida. Una tercera C tiene ambas válidas pero read solamente en esa base. Decide si cada una puede insertar y registra la puerta que falla. Aceptación: rechaza las tres por causas distintas y propone comprobar escritura permitida con el rol justo, nunca administración general.

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra el entorno y qué queda pendiente; no confundas nota con independencia.

- **24 h:** Identidad válida con read: puede escribir?
- **7 días:** readWrite en sólo base A: lectura en B?
- **30 días:** Certificado no confiable e identidad correcta: explica el bloqueo.

Consulta las claves de recuperación en la rectificación solo después del intento.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/13-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Autenticación](https://www.mongodb.com/docs/manual/core/authentication/) · [Autorización](https://www.mongodb.com/docs/manual/core/authorization/) · [TLS](https://www.mongodb.com/docs/manual/core/security-transport-encryption/)

[← Capítulo 12](12-replica-particion-y-disponibilidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 14 →](14-copia-restauracion-y-actualizacion.md)
