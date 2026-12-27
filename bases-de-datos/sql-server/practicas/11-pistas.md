# 11 · Pistas

[Capítulo](../capitulos/11-comprueba-una-copia-antes-de-restaurar.md)

VERIFYONLY no permite consultar filas. Usa un destino aislado y una fila testigo.

Anota tu predicción antes de consultar la [solución](11-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

BACKUP DATABASE crea respaldo, COPY_ONLY no altera cadena habitual, CHECKSUM comprueba páginas y flujo disponible; VERIFYONLY no restaura; FILELISTONLY enumera archivos.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una verificación exitosa prueba que una aplicación puede leer cada fila restaurada? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña comando BACKUP con COPY_ONLY y CHECKSUM. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: BACKUP con archivo nuevo. Completa solo los nombres y valores del caso.
- Intermedia: VERIFYONLY y FILELISTONLY. Comprueba que el primer caso sigue siendo válido.
- Difícil: Restaurar aislado y cotejar filas. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
