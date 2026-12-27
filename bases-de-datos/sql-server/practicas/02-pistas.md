# Pistas · 02

[Volver al capítulo](../capitulos/02-tipos-conversiones-y-texto-unicode.md)

1. Puedes crear dos filas con `VALUES` y ponerle un alias a la columna.
2. Usa `TRY_CONVERT` con el tipo de destino `decimal(8,2)`.
3. Deja el texto de origen en la primera columna. ¿Qué te dice si la segunda queda en `NULL`?


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

N delante de comillas indica Unicode; CAST fuerza un tipo; TRY_CONVERT retorna NULL si una conversión admitida falla.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué diferencia hay entre el literal con ñ y una cifra que no se puede convertir? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Presenta Piñón con texto Unicode y decimal exacto. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: N para Unicode y CAST decimal. Completa solo los nombres y valores del caso.
- Intermedia: TRY_CONVERT de cada entrada. Comprueba que el primer caso sigue siendo válido.
- Difícil: IS NULL distinto de cero confirmado. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
