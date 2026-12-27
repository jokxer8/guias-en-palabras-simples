# 09 · Pistas

Vuelve a preparar la consulta del ejemplo porque ya la liberaste. Cambia `@ficha` antes de cada `EXECUTE`, no el texto del `SELECT`.

[Volver al capítulo](../capitulos/09-reutiliza-consultas-y-lee-json.md) · [Rectifica tu solución](09-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

JSON_EXTRACT obtiene una ruta $.campo; JSON_UNQUOTE quita comillas del texto JSON; PREPARE fija SQL, EXECUTE USING enlaza variable y DEALLOCATE libera la consulta.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué valor devuelve el campo banco cuando no existe? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Devuelve el banco de ficha 3 mediante el procedimiento. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: CALL con ID. Completa solo los nombres y valores del caso.
- Intermedia: SET de variable y EXECUTE USING. Comprueba que el primer caso sigue siendo válido.
- Difícil: Diferenciar fila vacía y campo ausente. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
