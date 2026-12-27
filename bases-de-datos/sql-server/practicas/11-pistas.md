# Pistas · 11 · Comprueba una copia antes de restaurar

[Regresa al enunciado](../capitulos/11-comprueba-una-copia-antes-de-restaurar.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

COPY_ONLY no altera base diferencial

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál archivo debe ser nuevo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Diseña backup autorizado en ruta del servidor

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): BACKUP DATABASE GuiasCopiaNueva TO DISK=N'...' WITH COPY_ONLY,CHECKSUM

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

VERIFYONLY comprueba copia, FILELISTONLY inventaría

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué mensajes distinguen los comandos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Usa el archivo recién creado sin sobrescribir

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): RESTORE VERIFYONLY FROM DISK=... WITH CHECKSUM; RESTORE FILELISTONLY...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Verificación de archivo no prueba restauración

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué destino es aislado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Diseña comparación filas y acceso después de recuperación

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Tabla: archivo / restauración / filas / permisos

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/11-comprueba-una-copia-antes-de-restaurar.md)

VERIFYONLY no permite consultar filas. Usa un destino aislado y una fila testigo.

Anota tu predicción antes de consultar la [solución](11-rectifica-tu-solucion.md).

</details>
