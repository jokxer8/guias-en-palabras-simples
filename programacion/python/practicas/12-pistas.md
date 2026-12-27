# Pistas progresivas · Capítulo 12

[← Capítulo](../capitulos/12-separa-un-programa-en-modulos.md)

Abre una pista a la vez y vuelve a intentarlo antes de pasar a la siguiente. Registra la ayuda utilizada.

## Fácil · Reutiliza una fórmula

<details>
<summary>Pista 1</summary>

Una función devuelve el valor al que la llama.

</details>

<details>
<summary>Pista 2</summary>

Al ejecutar materiales.py directamente su __name__ vale __main__; qué valor tiene al importarlo desde prepara_clase.py?

</details>

<details>
<summary>Pista 3</summary>

Mantén la función fuera del bloque de prueba.

</details>

<details>
<summary>Pista 4</summary>

Completa `if __name__ == '___':` y decide cuáles instrucciones deben quedar dentro; la función compartida no debe depender de ejecutar directamente el archivo.

</details>

## Intermedia · Mantén una regla compartida

<details>
<summary>Pista 1</summary>

Compartir reglas evita copias divergentes.

</details>

<details>
<summary>Pista 2</summary>

Dos consumidores llaman capacidad para obtener plazas; si la regla cambia de cuatro a cinco, cuál debe ser el único archivo modificado?

</details>

<details>
<summary>Pista 3</summary>

Define la función una vez, llama desde dos programas.

</details>

<details>
<summary>Pista 4</summary>

`import capacidad`, luego usa punto para llamar a la función.

</details>

## Difícil · Entrega un pequeño lector modular

<details>
<summary>Pista 1</summary>

Combina funciones, archivos y conversión.

</details>

<details>
<summary>Pista 2</summary>

reglas_pedidos.py contiene la conversión; informe_pedidos.py abre pedidos.csv. Qué ocurriría si el módulo de reglas intentara abrir al importarse?

</details>

<details>
<summary>Pista 3</summary>

Regla numérica aislada; lector solo maneja registros de dos campos.

</details>

<details>
<summary>Pista 4</summary>

`import csv` y `import reglas_pedidos`; llama a la regla dentro del recorrido.

</details>

[Rectifica tu solución](12-rectifica-tu-solucion.md)
