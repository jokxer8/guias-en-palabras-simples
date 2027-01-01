# 17 · Práctica avanzada: recuperación y permisos

[← Capítulo 16](16-practica-intermedia-agrupacion-y-modelo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada**

## Antes de empezar: recupera y anticipa

Un archivo de una asociación debe poder recuperarse sin conceder acceso de escritura a quien solo consulta. Reúne lo aprendido de [roles](13-autenticacion-autorizacion-y-tls.md), [respaldo aislado](14-copia-restauracion-y-actualizacion.md) y [lotes](09-operaciones-por-lotes.md). Tu evidencia será un dictamen reproducible, no una afirmación de que un servidor real fue restaurado.

## Las piezas antes de escribir código

- Un permiso combina un recurso y una acción. El rol read en una base permite leer, no actualizar; readWrite añade acciones de escritura. Un TLS válido protege el canal, no reemplaza los permisos. Solo evalúa la matriz ficticia propuesta; no crees usuarios ni modifiques seguridad.
- Una copia recuperada debe cotejar identidad, valor y tipo, además de índices y consultas. _id distingue documentos; 4 numérico y "4" texto son valores de distinto tipo. Un conteo igual no demuestra identidad.
- Una réplica aporta disponibilidad, no sustituye un respaldo independiente. Distingue registro recuperado, metadato comprobado y acceso permitido. No utilices destinos reales ni opciones destructivas.

## Observa, predice y comprueba

Origen ID/cajas: A/2, B/0, C/5 (números). Destino X: A/2, B/0, D/5; destino Y: A/2, B/0, C/5. En ambos se verificó el índice de cajas. La cuenta ficticia Lectura tiene read sobre archivo_lab; se registró lectura permitida y actualización denegada. Predice cuál destino supera los tres controles y qué no demuestra una conexión cifrada.

<details><summary>Resultado esperado y explicación</summary>

X falla: falta C y sobra D aunque suma y conteo coinciden. Y coincide en el inventario y el índice; el rol queda comprobado únicamente en el escenario dado. TLS no autoriza escribir. Si se cambia C/5 por C/"5", Y falla por tipo. No hay recuperación real ejecutada.

</details>

<details><summary>Mapa visual después de tu predicción</summary>

![Coteja identidad → Comprueba índices → Verifica permisos](../assets/17-recorrido.svg)

</details>

## Tres retos independientes

Registra predicción, razonamiento, resultado y criterios de aceptación antes de abrir las pistas o la rectificación. Utiliza datos ficticios únicamente; una traza conceptual no equivale a ejecutar el motor.

### Fácil

Un respaldo de materiales tiene ID/cantidad 21/0,22/6,23/2 (numérico). Ensayo A tiene 21/0,22/6,25/2; B tiene 21/0,22/"6",23/2; C coincide con origen, índice cantidad verificado. En A y B el índice no fue comprobado; el fallo de inventario basta para rechazarlos. Clasifica A, B y C con tabla de ID faltante/sobrante, tipos y criterio de aceptación.

### Intermedia

Archivo ficticio con base sala_lab y otra base privada_lab. Lector tiene read solo en sala_lab, Operador readWrite solo en sala_lab. Traza lectura y actualización de sala_lab para ambos y lectura de privada_lab para ambos, suponiendo que ninguno tiene permisos adicionales. Entrega una matriz y qué prueba negativa repetirías después de restaurar.

### Difícil

Inventario a las 08:00: ID 40/3,41/0. A las 09:00 se añade 42/5. Réplica activa a las 09:15; copia de 08:00 intacta. Ensayo aislado conserva 40/3 y 41/0 y sus tipos; índice no comprobado, cuenta lectora puede actualizar inesperadamente. Redacta decisión, evidencia ausente y alcance temporal; no ejecutes cambios. Aceptación: distingue pérdida desde copia, metadato, permiso y disponibilidad.

[Pistas progresivas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. No es una nota acumulativa ni acredita dominio de producción.

- **24 h:** origen P/0 y Q/7; destino P/0,R/7: dictamen por identidad.
- **7 días:** lector lee base A y modifica base A: qué prueba falla?
- **30 días:** copia 10:00, alta ID 9 a las 11:00, réplica disponible: qué garantiza la copia?

Consulta las [claves de recuperación](../practicas/17-rectifica-tu-solucion.md#recuperación-después-del-intervalo) después del intervalo. Repite los retos sin ayuda antes de decidir si avanzas.

**Validación documental:** referencias revisadas; motor pendiente. [Contraprueba de diseño](../practicas/17-rectifica-tu-solucion.md#contraprueba-de-diseño).

[mongorestore](https://www.mongodb.com/docs/database-tools/mongorestore/) · [Roles integrados](https://www.mongodb.com/docs/manual/reference/built-in-roles/)

[← Capítulo 16](16-practica-intermedia-agrupacion-y-modelo.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada**
