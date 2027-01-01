# 18 · Rectifica tu solución

[← Capítulo](../capitulos/18-practicas-avanzadas.md) · [Capítulos](../capitulos/README.md)

Consulta después del intento.

<details>
<summary>Reto Fácil · Respuesta y razonamiento</summary>

Residuos [-2 1 0],[-3 1 0],[2 2 -2]; verdadero,falso,verdadero. Sin abs el caso -3 pasa indebidamente. Corrige y reintenta [4 7],[4 10]→falso.

Guarda esta función en `cumple.m` (un archivo aparte como en 05):

~~~matlab
function ok = cumple(objetivo, obtenido)
    ok = all(abs(obtenido-objetivo)<=2);
end
~~~

Desde otro guion invoca `cumple([4 7 9],[2 8 9])`, `cumple([4 7 9],[1 8 9])`, `cumple([4 7 9],[6 9 7])`; cada llamada es independiente.

</details>

<details>
<summary>Reto Intermedia · Respuesta y razonamiento</summary>

x=[3;1], residuo [0;0]. Variante [2;2] produce [6;4], residuo [-1;0]. Nuevo b: x=[3;2]. Corrige solución, no alteres b para justificarla. Reintento b=[9;6]→[3;3].

~~~matlab
A = [2 1;1 1];
b = [7;4];
x = A\b;
disp(x)
disp(A*x-b)
disp(A*[2;2]-b)
b = [8;5];
x = A\b;
disp(x)
disp(A*x-b)
~~~

El residuo se calcula después de resolver el sistema, nunca se cambia b para hacer desaparecer una diferencia.

</details>

<details>
<summary>Reto Difícil · Respuesta y razonamiento</summary>

Energías 13,12,11; alerta sí,no,no. >= genera falsa alerta con 5, trapz sin t da 8,7.5,7; corrige ambas comparaciones. Reintento última potencia 7→14 y alerta; si no hay MATLAB, solo predicción, medición pendiente.

Crea `energia.csv` con las filas del reto y ejecuta en su carpeta:

~~~matlab
T = readtable("energia.csv");
plot(T.Tiempo,T.Potencia)
disp(trapz(T.Tiempo,T.Potencia))
disp(any(T.Potencia>5))
~~~

Repite en copias donde solo cambia la última potencia. Guarda conjuntamente las tres salidas y una contraprueba con >=. La medición de tiempo es opcional según entorno; aplica timeit siguiendo el capítulo 15 a un cálculo, no al dibujo.

</details>

<details>
<summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h 2, cumple; 7 días x=[3;2], ambas correctas; 30 días área 4+12=16, sin alerta; v final 6 genera alerta y área17.5.

</details>

**Nuevo intento:** aplica el cambio y conserva evidencia de autonomía y entorno.
