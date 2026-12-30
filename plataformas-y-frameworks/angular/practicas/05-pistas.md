# 05 · Pistas progresivas

[Capítulo](../capitulos/05-comunica-componentes-con-entradas-y-salidas.md) · [Rectificación](05-rectifica-tu-solucion.md)

Abre una ayuda a la vez, intenta de nuevo.

## Fácil · Materiales

<details>
<summary>Pista 1</summary>

La entrada se lee como señal; la salida transporta texto.

</details>

<details>
<summary>Pista 2</summary>

Si la segunda tarjeta muestra Papel, qué dato tendría que recibir el padre al pulsarla?

</details>

<details>
<summary>Pista 3</summary>

Traza primero tres columnas: nombre visible, dato emitido, último pedido. El valor inicial pertenece al padre.

</details>

<details>
<summary>Pista 4</summary>

Completa el cuerpo de elegir: this.pedido.emit(this.__()); luego une un receptor a la señal del padre.

</details>

## Intermedia · Horarios

<details>
<summary>Pista 1</summary>

Cambiar una entrada no emite una salida por defecto.

</details>

<details>
<summary>Pista 2</summary>

Distingue la hora de la segunda tarjeta de la selección ya guardada. Qué pasa si cambias la hora sin pulsar la tarjeta?

</details>

<details>
<summary>Pista 3</summary>

Traza la pareja valor mostrado y valor guardado en los cuatro pasos. La salida solo se emite en elegir().

</details>

<details>
<summary>Pista 4</summary>

Para la segunda tarjeta enlaza [hora]="segunda()" y cambia segunda desde el botón del padre; completa el receptor.

</details>

## Difícil · Dos fallos

<details>
<summary>Pista 1</summary>

Los datos se pueden perder al emitir o al escuchar.

</details>

<details>
<summary>Pista 2</summary>

Compara la etiqueta Azul con el valor que sale y luego con el argumento de guardar.

</details>

<details>
<summary>Pista 3</summary>

Traza tres escenarios y busca en qué punto desaparece Azul; el primer botón es control que ya pasa.

</details>

<details>
<summary>Pista 4</summary>

En elegir sustituye la cadena fija por una lectura de entrada; en el segundo receptor sustituye la cadena fija por el dato del evento. Identifica los nombres correctos.

</details>
