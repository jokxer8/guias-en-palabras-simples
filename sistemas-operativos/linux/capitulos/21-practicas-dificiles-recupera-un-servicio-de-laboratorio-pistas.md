# 21 · Pistas progresivas

[Volver al ejercicio](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md) · [Rectifica tu solución](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-rectifica-tu-solucion.md)

Para A y B consulta el ejemplo guiado y verifica cada paso. Si haces C, abre una pista por vez; no abras la solución ni prepares la avería tú mismo.

<details><summary>Pista 1 · Concepto</summary>

El estado del servicio, el puerto, la respuesta y la integridad del contenido son capas independientes. Una capa puede funcionar y otra no.

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

¿Qué evidencia observarías si el servicio no puede iniciar? ¿Qué observarías si está escuchando pero entrega otro contenido? ¿Cuál coincide con el síntoma de tu caso?

</details>

<details><summary>Pista 3 · Organización del problema</summary>

Haz una tabla: hipótesis, prueba de lectura, predicción y observación. Descarta causas que no concuerden. Examina el diario de la unidad y contrasta la configuración con archivos locales de la VM antes de editar.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Consulta `systemctl --user status eps-aula21-eval.service`, `journalctl --user -u eps-aula21-eval.service -n 15 --no-pager` y `systemctl --user cat eps-aula21-eval.service`. Si hay respuesta, guárdala aparte y compárala con la referencia. Solo después de identificar una causa, respalda y cambia la configuración mínima, vuelve a cargarla y repite las pruebas en los dos arranques. No modifiques otros servicios.

</details>
## A2 · Separa evidencias

<details><summary>Pista 1</summary>

Un estado del gestor de servicios no describe el contenido entregado.

</details>

<details><summary>Pista 2</summary>

Qué herramienta puede observar la respuesta sin cambiarla?

</details>

<details><summary>Pista 3</summary>

Crea una fila para estado, respuesta y comparación de archivos.

</details>

<details><summary>Pista 4</summary>

Anota unidad, escucha local, respuesta y comparación por separado; una comparación demuestra una propiedad diferente a cada observación anterior.

</details>

## C-D · Expedientes de lectura

### Expediente D1

<details><summary>Pista 1 · D1</summary>

Una unidad fallida puede no haber creado proceso; el puerto ausente es compatible con ese estado, pero no lo explica por sí mismo.

</details>

<details><summary>Pista 2 · D1</summary>

¿Qué parte de la configuración corresponde al paso EXEC que aparece en el diario?

</details>

<details><summary>Pista 3 · D1</summary>

Contrasta el nombre del ejecutable que el diario intentó iniciar con los dos nombres del inventario. No compares solo el puerto.

</details>

<details><summary>Pista 4 · D1</summary>

Completa una tabla: ejecutable configurado / ejecutable disponible / directorio válido / escucha. Propón una sola modificación de la unidad que repare el campo discrepante.

</details>

### Expediente D2

<details><summary>Pista 1 · D2</summary>

HTTP 200 prueba que hubo respuesta, no que el texto sea el exigido por el encargo.

</details>

<details><summary>Pista 2 · D2</summary>

¿Qué fichero de la maqueta contiene exactamente la frase recibida, y cuál contiene la referencia?

</details>

<details><summary>Pista 3 · D2</summary>

Coteja el directorio de trabajo con los dos archivos candidatos. Conserva la referencia y la dirección local.

</details>

<details><summary>Pista 4 · D2</summary>

Tabla: origen configurado / página devuelta / origen previsto / referencia. Decide cuál campo ajustar únicamente después de comparar sus contenidos.

</details>

## B · Persistencia sin confundir arranque y contenido

<details><summary>Pista 1 · B (concepto)</summary>

La prueba de un segundo arranque requiere un identificador distinto, y la prueba de contenido requiere comparar los bytes, no solo ver que la unidad está activa.

</details>

<details><summary>Pista 2 · B (pregunta)</summary>

Si ves una respuesta HTTP correcta después de cerrar y abrir el navegador, ¿qué observarías para distinguir eso de reiniciar la VM?

</details>

<details><summary>Pista 3 · B (organización)</summary>

Prepara dos columnas de evidencia (arranque inicial y arranque posterior). En cada una apunta identificador privado, estado de unidad, escucha local, HTTP y comparación de respuesta con referencia.

</details>

<details><summary>Pista 4 · B (estructura parcial)</summary>

Primera columna: ID A, estado, destino de escucha, código de solicitud, resultado de comparación. Segunda columna: ID B, mismos campos. Si no puedes comprobar que A y B son distintos, deja persistencia pendiente; no sustituyas la comparación por estado activo.

</details>
