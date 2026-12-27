# 06 · Rectifica tu solución

[← Capítulo](../capitulos/06-conjuntos-y-logica.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~matlab
a = [1 2 2 4];
b = [2 5];
disp(intersect(a,b))
disp(ismember(a,b))
~~~
La coincidencia única es 2; máscara [0 1 1 0] conserva las cuatro posiciones, incluidas ambas apariciones del 2.

**Si tu intento falla:** No confundas [2] con la máscara [0 1 1 0].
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

**Si tu intento falla:** Las piezas listas no solicitadas se obtienen al invertir argumentos de setdiff.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~matlab
solicitudes = [3 7 7 9];
listas = [7 9 4];
disp(setdiff(solicitudes,listas))
mascara = ismember(solicitudes,listas);
disp(solicitudes(mascara & (solicitudes > 7)))
listas = [listas 3];
disp(setdiff(solicitudes,listas))
mascara = ismember(solicitudes,listas);
disp(solicitudes(mascara & (solicitudes > 7)))
~~~
Pendiente inicial 3; filtro retorna 9. Tras agregar 3 no quedan pendientes; filtro sigue 9. Si consultas intersect solo, pierdes la repetición de 7 que sí conserva la máscara.

**Diagnóstico orientativo:** Devuelve 7 una vez cuando se necesitaban todas sus posiciones: distingue conjunto único y máscara.

**Si tu intento falla:** intersect no permite asignar un resultado a cada 7 repetido; usa ismember sobre las solicitudes originales.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Para [4 4 7] y [4 8], identifica coincidencia única y máscara. Conserva tu predicción y registra qué ocurrió.
