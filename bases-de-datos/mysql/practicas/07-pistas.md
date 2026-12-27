# 07 · Pistas

[Volver al capítulo](../capitulos/07-limpia-texto-y-convierte-una-hora.md)

Obtén el día local de `2026-12-19 05:00:00` UTC. Prueba también `TRIM(NULL)`.

**Pista:** Primero convierte a -04:00. NULL sigue siendo NULL al pasar por TRIM.

[Rectifica tu solución](./07-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

TRIM quita espacios de extremos, NULLIF vuelve NULL una cadena vacía; CONVERT_TZ cambia representación temporal y DATE toma la parte de fecha.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una hora UTC antes de 04:00 corresponde a qué día en UTC−04? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Normaliza los canales y sustituye ausencia por 'sin canal'. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: TRIM, NULLIF y COALESCE anidados. Completa solo los nombres y valores del caso.
- Intermedia: CONVERT_TZ antes de DATE. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar salida entre dos zonas. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
