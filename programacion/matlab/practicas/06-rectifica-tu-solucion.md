# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-conjuntos-y-logica.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

`intersect` devuelve 2 una sola vez; `ismember` marca ambas posiciones del 2.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~matlab
solicitudes = [12 13 12 16];
listas = [16 12 20];
disp(intersect(solicitudes, listas))
disp(setdiff(solicitudes, listas))
mascara = ismember(solicitudes, listas);
disp(mascara)
disp(solicitudes(mascara & (solicitudes >= 15)))
disp(setdiff(listas, solicitudes))
~~~

Resultados esperados: [12 16], 13, [1 0 1 1], 16 y 20. La coincidencia cuenta identificadores, no unidades físicas; para inventario de cantidades necesitarías conservar las frecuencias.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Pendientes 3; lista filtrada 9; tras añadir 3 ya no hay pendientes. Máscara `ismember` conserva posiciones.

**Diagnóstico orientativo:** Devuelve 7 una vez cuando se necesitaban todas sus posiciones: distingue conjunto único y máscara.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
