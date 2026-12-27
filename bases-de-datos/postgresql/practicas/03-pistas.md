# 03 · Pistas

[Volver al capítulo](../capitulos/03-tiempo-zonas-e-intervalos.md)

Añade 45 minutos, no 90, y devuelve solo la hora de devolución en UTC.

Suma el intervalo al instante antes de convertirlo. Usa UTC como destino, no la zona de tu computadora.

[Ver solución](./03-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

TIMESTAMPTZ representa un instante; AT TIME ZONE presenta su hora local; INTERVAL suma duración.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Al representar 09:00−04 en UTC qué hora cambia? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Muestra hora UTC y Santo Domingo. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: TIMESTAMPTZ y AT TIME ZONE. Completa solo los nombres y valores del caso.
- Intermedia: Sumar INTERVAL antes de presentar. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar mismo instante UTC y local. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
