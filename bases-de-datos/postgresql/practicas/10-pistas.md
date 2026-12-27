# 10 · Pistas

[Capítulo](../capitulos/10-limita-un-rol-a-los-datos-que-necesita.md)

Concede únicamente `SELECT (actividad)` y prueba cada columna en ejecuciones separadas.

Anota tu predicción antes de consultar la [solución](10-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

NOLOGIN no permite entrar directamente; GRANT SELECT (titulo) concede columna específica; SET LOCAL ROLE simula permisos durando la transacción.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué resultado esperas al pedir contacto con rol limitado? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña permiso de lectura de titulo únicamente. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: GRANT SELECT(titulo) por columna. Completa solo los nombres y valores del caso.
- Intermedia: GRANT SELECT(codigo) al mismo rol. Comprueba que el primer caso sigue siendo válido.
- Difícil: Prueba negativa en transacción separada. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
