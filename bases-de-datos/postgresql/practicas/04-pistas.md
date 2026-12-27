# 04 · Pistas

[Volver al capítulo](../capitulos/04-tablas-texto-y-null.md)

Lista solo los ID cuyo texto no tiene información después del recorte.

**Pista:** Convierte el texto vacío en nulo y usa IS NULL.

[Rectifica tu solución](./04-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

btrim recorta espacios; NULLIF convierte igualdad con cadena vacía en NULL; COALESCE toma alternativa; IS NULL detecta valor original ausente.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué queda al recortar una cadena compuesta solo de espacios? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Muestra nombres recortados sin alterar tabla. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: btrim aplicado al nombre. Completa solo los nombres y valores del caso.
- Intermedia: NULLIF y COALESCE. Comprueba que el primer caso sigue siendo válido.
- Difícil: IS NULL en dato original y en recorte. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
