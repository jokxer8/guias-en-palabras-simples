# 10 · Sistemas lineales y descomposición

[← Capítulo 09](09-transformaciones-imagenes-y-graficos-3d.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 11 · Interpolación e integración](11-interpolacion-e-integracion.md)

**Meta:** Resolver un sistema de dos ecuaciones, comprobarlo por sustitución y reutilizar una descomposición cuando cambia solo el total.

### Antes de continuar

**Requisitos:** Retoma [productos y dimensiones](03-operadores-y-dimensiones.md) y [funciones](05-funciones-y-ayuda.md). MATLAB opcional; puedes resolver las ecuaciones manualmente y dejar ejecución pendiente.

**Recupera sin mirar:** Multiplica [2 1; 1 3] por [2; 3]. Explica por qué cada fila representa una combinación distinta.

## Antes de escribir

Una tienda vende cajas pequeñas y grandes; no conoce sus precios, pero sí los totales de dos compras diferentes. Un sistema lineal permite determinar los precios cuando las dos ecuaciones aportan información independiente.

- Una ecuación lineal combina incógnitas multiplicadas por constantes. Si s y g son los precios, 2s+g=11 y s+3g=18 son dos ecuaciones. La matriz A guarda los coeficientes [2 1; 1 3]; la columna b guarda los totales [11;18]; la columna x contiene los precios en el mismo orden.
- En MATLAB `x = A\b` usa barra invertida (división izquierda) para resolver A*x=b. No significa dividir cada celda por otra. El resultado es una columna. `A*x` reconstruye las compras con los precios calculados.
- `r = A*x-b` es el **residuo**, la diferencia entre total reconstruido y objetivo. Cero indica concordancia exacta; con cálculos de punto flotante pueden aparecer pequeñas diferencias. `abs(r)` obtiene los valores absolutos, y `max(abs(r))` el mayor. Comparar con tolerancia 1e-9 (0.000000001) evita exigir igualdad exacta para estos ejemplos.
- `d = decomposition(A)` prepara información reutilizable de la matriz; `d\b` resuelve el sistema con ella. Cambiar solo b permite reutilizar d; al cambiar A hay que recalcular d. MATLAB selecciona un método numérico apropiado; no hace falta obtener la inversa.
- Si una fila es múltiplo exacto de otra, las ecuaciones no son independientes; si el total también es múltiplo quizá hay infinitas soluciones, si no, son incompatibles. Un residuo pequeño no prueba por sí solo unicidad. Aquí resolvemos solo matrices cuadradas independientes y analizamos manualmente el caso singular.


### ¿Por qué y para qué?

Cuando hay dos compras distintas con cantidades conocidas, el sistema conecta sus totales y permite deducir incógnitas. Preparar una descomposición ahorra repetir trabajo cuando los coeficientes no cambian.

## Del ejemplo a una hipótesis

**Predice primero:** Qué precios podrían cumplir simultáneamente las compras 2s+g=11 y s+3g=18? Anota un par y comprueba ambas ecuaciones antes de leer el código.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

1. Crea `precios.m`:

~~~matlab
A = [2 1; 1 3];
b = [11; 18];
x = A\b
r = A*x - b
max(abs(r))
~~~

Espera s=3 y g=5: 2×3+5=11 y 3+3×5=18. El residuo esperado es cero o cercano. Si intercambias los precios, 2×5+3=13; no sirve aunque ambas cifras parezcan razonables.

2. En el mismo archivo añade:

~~~matlab
d = decomposition(A);
b2 = [13; 19];
x2 = d\b2
r2 = A*x2 - b2
max(abs(r2))
~~~

Aquí el nuevo par es (4,5). Se preparó una sola vez A; reutilízala solo cuando las cantidades de cajas no cambien. Si A cambia a [3 1; 1 3], la primera compra requiere otra combinación: prepara otra descomposición, no uses d antigua. Para examinar una matriz singular, mira [2 1; 4 2]: la segunda combinación duplica la primera. No ejecutes una resolución singular como si diera un precio único.

![Coeficientes A y totales b modelo; Resolver x = A dividido izq. b precios; Comprobar A × x − b residuo](../assets/mapa-10.svg)

</details>

### ¿Cuándo usarlo?

Usa el operador de división izquierda en sistemas lineales; una descomposición es útil al cambiar muchas veces b con A fija. Para datos inconsistentes o matrices singulares, investiga el modelo antes de aceptar números.

### Prácticas independientes

Usa datos ficticios, anota tu predicción y conserva código o traza y resultado. Resuelve sin ver las ayudas primero; si no hay entorno, marca ejecución pendiente.

#### 1 · Fácil — reconstrucción

Dos mezclas: A=[1 2;3 1], b=[12;11]. Halla x, reconstruye ambas ecuaciones y guarda el máximo residuo.

**Aceptación:** Conserva el significado de cada incógnita y verifica ambas compras, no solamente una.

#### 2 · Intermedia — reutilización

En un taller A=[2 3; 1 2]. Dos totales separados: b1=[13;8], b2=[18;11]. Prepara d una vez y calcula las dos soluciones; entrega ambas reconstrucciones y dos residuos.

**Aceptación:** Misma A y diferentes b; cada resultado satisface sus propios totales. No basta copiar el primer resultado.

#### 3 · Difícil — detectar modelo deficiente

Un colega usa A=[1 2;2 4] con b=[7;14] y luego b=[7;15]. Explica si puede garantizar un único precio en cada caso; crea una segunda ecuación independiente [2 1] con total 8, conserva la primera y resuelve. Entrega análisis y reconstrucción.

**Aceptación:** Distingue redundancia de contradicción; comprueba independencia del sistema corregido sin aceptar una cifra por coincidencia.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica tu decisión, registra cualquier síntoma y el caso que lo detecta.
- En 24 h: Con A=[1 2;2 1], b=[8;7], obtén y sustituye los precios.
- En 7 días: Con la misma A resuelve [11;10] y [7;11] usando una sola descomposición; compara los dos residuos.
- En 30 días: Un catálogo modifica cantidades a [1 3;2 1] y conserva b=[10;7]. Decide si se puede conservar la descomposición anterior. Resuelve y explica qué comprobarás.

[Ver pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** ejercicio y contrapruebas de diseño revisadas. Documentación MATLAB R2026b cotejada; ejecución y gráficos en MATLAB pendientes. Los resultados se presentan como cálculo razonado. Validación pedagógica con estudiantes pendiente.

Fuentes: [Matriz y sistemas lineales](https://www.mathworks.com/help/matlab/linear-algebra.html) · [decomposition](https://www.mathworks.com/help/matlab/ref/decomposition.html) · [mldivide](https://www.mathworks.com/help/matlab/ref/double.mldivide.html).

[← Capítulo 09](09-transformaciones-imagenes-y-graficos-3d.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 11 · Interpolación e integración](11-interpolacion-e-integracion.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta entorno, registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) se usa al cerrar módulo, no para esta lectura.
