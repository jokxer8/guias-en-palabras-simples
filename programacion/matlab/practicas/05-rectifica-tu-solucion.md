# 05 · Rectifica tu solución

[← Capítulo](../capitulos/05-funciones-y-ayuda.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Guarda como doble.m (la función y el archivo comparten nombre):

~~~matlab
function salida = doble(x)
    salida = 2*x;
end
~~~
En Command Window ejecuta `disp(doble(3))` y `disp(doble(0))`: 6 y 0. La variable salida devuelve el resultado al llamador.

**Si tu intento falla:** Si el cálculo solo usa disp, no entrega valor de retorno para reutilizar.
</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Una posibilidad es guardar `areaRectangulo.m`:

~~~matlab
function area = areaRectangulo(base, altura)
% AREARECTANGULO calcula el area de un rectangulo.
% Entradas: base y altura; salida: unidades cuadradas.
    area = base * altura;
end
~~~

En Command Window:

~~~matlab
disp(areaRectangulo(7, 4))
disp(areaRectangulo(2, 9))
disp(areaRectangulo(0, 5))
help areaRectangulo
~~~

Esperas 28, 18 y 0, más el texto de ayuda. Cero es una entrada admitida para este ejercicio. No es una validación geométrica completa.

**Comprobación editorial:** Sintaxis cotejada con documentación oficial de MATLAB R2026b; ejecución en MATLAB pendiente. Las salidas son predicciones calculadas.

**Si tu intento falla:** Una función área con una sola entrada no permite variar base y altura independientemente.
</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Guarda como unidades.m:

~~~matlab
function total = unidades(cajas,piezas)
% UNIDADES calcula piezas recibidas según cajas y piezas por caja.
% Entradas: cajas, piezas; salida: total de piezas.
    total = cajas*piezas;
end
~~~
En Command Window, desde la carpeta del archivo:

~~~matlab
disp(unidades(2,7))
disp(unidades(0,9))
disp(unidades(1,3))
help unidades
~~~
Predice 14,0,3. El segundo retorno demuestra que no se devuelve una constante; help debe describir ambos parámetros y salida. Si no reconoce la función, revisa archivo unidades.m y carpeta actual, no cambies la multiplicación.

**Diagnóstico orientativo:** MATLAB dice función no reconocida: comprueba nombre de archivo, función y carpeta actual.

**Si tu intento falla:** Si help muestra otra función, confirma carpeta y nombre antes de corregir la fórmula.
</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.

**Un intento nuevo sin consultar:** Guarda triple.m con entrada y salida; prueba 4 y 0. Conserva tu predicción y registra qué ocurrió.
