# 17 · Prácticas intermedias

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)

**Meta:** Combinar máscaras, ciclos y estimaciones sobre datos numéricos sin perder unidades ni registros.

### Antes de continuar

Retoma [máscaras](06-conjuntos-y-logica.md), [gráficas](08-graficas-2d-y-subgraficas.md), [integración](11-interpolacion-e-integracion.md) y [tablas](13-archivos-agrupacion-y-datos-grandes.md). Resuelve en una carpeta de práctica; si falta entorno, documenta tus predicciones sin afirmar ejecución.

## Antes de escribir

Una estación toma medidas a tiempos desiguales. Un informe que confunde el número de muestras con la duración puede parecer correcto pero exagerar el resultado. La máscara lógica selecciona solo las posiciones que cumplen una condición, como vimos en 06. Recupera `trapz(t,v)` de 11: suma áreas de trapecios usando la distancia entre tiempos, no el índice. Una gráfica de línea une pares de tiempo y medida, pero no demuestra que el fenómeno sea realmente lineal entre ellos. Trabaja con datos ficticios en un archivo .m nuevo.

## Del ejemplo a una hipótesis

**Predice primero:** Medidas t=[0 2 5], v=[2 4 2]. Predice qué valores cumplen v>=3, luego el área aproximada.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
t = [0 2 5];
v = [2 4 2];
disp(v(v>=3))
disp(trapz(t,v))
~~~

Solo 4; área (2+4)*2/2+(4+2)*3/2=15. Si cambias el último tiempo a 4, el área baja a 12; la máscara no cambia. Si omites t, trapz supone pasos de 1 y devuelve 6: compara unidades antes de aceptar.

![Prácticas intermedias: Máscara — Conserva límites · Tiempo — Distancias reales · Informe — Suma y conteo](../assets/mapa-17.svg)

</details>

### Prácticas independientes

Anota predicción y razonamiento antes de consultar ayuda; registra ejecución real o pendiente.

#### 1 · Fácil

**Selecciona mediciones.** Valores [1 4 3 0 5]; identifica los valores entre 2 y 4 incluidos, usando una máscara y un ciclo alternativo. Sustituye 3 por 2.

**Aceptación:** Entrega ambas listas y comprueba inclusión de extremos, interior y exterior.

#### 2 · Intermedia

**Compara muestras.** Dos lecturas: t=[0 1 4], v=[1 5 1]. Calcula una gráfica con tiempos reales y estima la integral. Repite con t=[0 2 4].

**Aceptación:** Entrega los tres pares, dos áreas y justifica si la segunda igualdad es suficiente para demostrar que usas los tiempos.

#### 3 · Difícil

**Agrupa mediciones.** Prepara CSV UTF-8 con encabezado Sala,Cantidad y filas A,2; B,0; A,5; B,4; A,1 (una por línea). Calcula suma, conteo y promedio por sala; después agrega una fila B,0.

**Aceptación:** Entrega archivo y tabla de ambos estados; conserva ceros y muestra cómo detectar que se promedió un único registro.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica qué caso revela cada defecto y qué evidencia falta.
- 24 h: selecciona 1–3 inclusive en [0 1 2 3 4].
- 7 días: t=[0 2 3],v=[2 6 0]; estima área.
- 30 días: dos lotes A,2; A,4 y A,9. Decide qué cifras conservar para la media.

[Ver pistas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

**Práctica final intermedia:** integra competencias anteriores. Si falta evidencia, retorna a la lección indicada; continúa a 18 después de tu intento.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2027-01-01.md); evaluación de estudiantes pendiente.

Fuentes:  [trapz](https://www.mathworks.com/help/matlab/ref/trapz.html) · [Indexación lógica](https://www.mathworks.com/help/matlab/math/array-indexing.html) · [readtable](https://www.mathworks.com/help/matlab/ref/readtable.html).

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
