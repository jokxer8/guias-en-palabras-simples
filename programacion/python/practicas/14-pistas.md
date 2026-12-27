# Pistas · Capítulo 14

[← Volver al capítulo](../capitulos/14-comprueba-las-reglas-con-pruebas.md) · [Rectifica tu solución](14-rectifica-tu-solucion.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Una caja contiene ocho cuadernos; deriva cada expectativa multiplicando en papel, no copiando la función.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué ocurriría con cero cajas si por error el multiplicador fuese 7 en vez de 8?

</details>

<details><summary>Pista 3 · Organiza</summary>

número_cuadernos.py define la regla; prueba_cuadernos.py comprueba solo 0 y 3 cajas, sin repetir la fórmula.

</details>

<details><summary>Pista 4 · Estructura</summary>

Escribe un assertEqual por caso usando dos valores esperados obtenidos en papel; FAIL significa discrepancia, ERROR significa que la prueba no llegó a comparar.

</details>


## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

La función recibe cajas y devuelve cajas por seis; no imprime nada.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Separa la función de su archivo de pruebas.

</details>

<details><summary>Pista 3 · Organiza</summary>

Los métodos empiezan por test_ y reciben self. Usa assertEqual para cada valor calculado y el esperado.

</details>

<details><summary>Pista 4 · Estructura</summary>

Cuando cambies el multiplicador, ¿qué pasa con una cantidad de cero?

</details>


## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Para reparto de pases, la tarifa fijada es 7; la expectativa debe venir del encargo, no de la implementación que falló.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué dice la multiplicación manual para tres pases a 7 frente a la salida real? Si coinciden, revisa la expectativa que falló.

</details>

<details><summary>Pista 3 · Organiza</summary>

Mantén una copia con tarifa 7; prepara regla equivocada y expectativa equivocada en pruebas distintas para comparar ambos fallos.

</details>

<details><summary>Pista 4 · Estructura</summary>

Construye los tres assertEqual con resultados calculados para 0, 3 y 5 pases; en la copia auxiliar cambia solamente un valor esperado o una tarifa. Comprueba si el informe identifica el caso afectado.

</details>
