# Pistas · 15 · Práctica avanzada: restauración verificada con InnoDB

[Regresa al enunciado](../capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

InnoDB mantiene transacción y FK

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas unidades de producto1?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta filas y suma por producto antes de copia

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

En terminal: `mysqldump --___ ... origen > archivo-nuevo.sql`. Selecciona la opción de consistencia enseñada para tablas transaccionales, luego registra conteos y unidades.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Restaurar es prueba separada

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué destino no contiene registros previos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Importa a nuevo destino autorizado y compara esquema/filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): mysql ... destino < archivo-nuevo.sql

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

FK exige producto existente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué producto tiene el movimiento inválido?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ensaya solo copia, registra rechazo y tres filas intactas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT INTO movimientos VALUES(...,id inexistente,...)

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md)

Crea las bases vacías antes de importar y usa un archivo nuevo. El producto nuevo puede ser ID 3 y los movimientos ID 4 y 5. No confundas el recuento global con el total de unidades. Prueba la restricción solo en la base restaurada; un error aquí es el resultado esperado.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

</details>
