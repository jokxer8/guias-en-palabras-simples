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
