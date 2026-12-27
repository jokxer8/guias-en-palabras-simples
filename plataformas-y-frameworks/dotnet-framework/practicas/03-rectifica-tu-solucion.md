# 03 · Rectifica tu solución

[← Capítulo](../capitulos/03-trabaja-con-texto-fechas-y-cultura.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`Trim()` produce Mesa; formatos pueden mostrar 7.50/7,50 sin cambiar decimal.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Una solución toma `"  Papel blanco  ".Trim()`, crea `new DateTime(2027, 2, 14)` y declara `decimal precio = 4.25m;`. Con los patrones del capítulo, las líneas son `Papel blanco`, `2027-02-14`, `4,25` y `4.25`. Con cero deben terminar en `0,00` y `0.00`. La llamada ToString devuelve una cadena; precio sigue siendo decimal. Comprueba el destino Framework 4.8 y anota la salida real o ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Texto Cinta, fecha 2027-03-03 para formato fijo, valor igual con culturas; cero conserva formato definido.

**Diagnóstico orientativo:** El precio aparece con coma: comprueba cultura de formato antes de concluir que cambió el número.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
