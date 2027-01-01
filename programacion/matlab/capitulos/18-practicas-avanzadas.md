# 18 · Prácticas avanzadas

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido editorial** · [Volver a la portada](../README.md)

**Meta:** Construir y comprobar un informe numérico reproducible con decisiones explícitas, límites y resultados independientes.

### Antes de continuar

Retoma [máscaras](06-conjuntos-y-logica.md), [gráficas](08-graficas-2d-y-subgraficas.md), [integración](11-interpolacion-e-integracion.md) y [tablas](13-archivos-agrupacion-y-datos-grandes.md). Repasa además [sistemas](10-sistemas-lineales-y-descomposicion.md) y [diagnóstico](15-diagnostico-rendimiento-y-buenas-practicas.md). `any` comprueba si al menos un elemento satisface la condición; por ejemplo, any([2 5]>3) devuelve verdadero. Resuelve en una carpeta de práctica; si falta entorno, documenta tus predicciones sin afirmar ejecución.

## Antes de escribir

Una cooperativa quiere comparar resultados estimados con objetivos. Antes de medir rendimiento, hay que comprobar las reglas. Una función de cálculo recibe datos y devuelve un resultado; una clase de valor reúne estado y métodos (14), pero un informe pequeño puede resolverse con funciones simples. Para comparar dos vectores, resta posición por posición: el residuo es la diferencia entre valor calculado y objetivo. Una diferencia cero es un dato válido. `abs` mide magnitud sin signo: abs(-2) devuelve 2. Usa `all` para preguntar si todas las diferencias satisfacen el límite; all([2 5]<=3) devuelve falso (solo 2 cumple). Un informe reproducible conserva datos, regla, resultado, contraprueba y entorno.

## Del ejemplo a una hipótesis

**Predice primero:** Objetivos [5 9 6], obtenidos [4 11 6]; tolerancia 1 inclusive. Predice diferencias y si todos cumplen.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
objetivo = [5 9 6];
obtenido = [4 11 6];
d = obtenido-objetivo;
disp(d)
disp(all(abs(d)<=1))
~~~

Diferencias [-1 2 0]; falso. Cambia solo obtenido(2)=10: [-1 1 0], verdadero. Con sum(d)<=1 ambos estados pasarían; las diferencias pueden compensarse. Elige comprobación por posición si cada medida debe cumplir.

![Prácticas avanzadas: Datos — Conserva entradas · Regla — Prueba cada residuo · Evidencia — Repite y documenta](../assets/mapa-18.svg)

</details>

### Prácticas independientes

Anota predicción y razonamiento antes de consultar ayuda; registra ejecución real o pendiente.

#### 1 · Fácil

**Verifica el modelo.** Diseña función que reciba objetivo y obtenido de igual longitud y devuelva si todas las diferencias absolutas son <=2. Prueba objetivo [4 7 9], obtenido [2 8 9], luego [1 8 9] y [6 9 7].

**Aceptación:** Entrega traza de las tres llamadas y demuestra que no se confunde el signo con la magnitud.

#### 2 · Intermedia

**Contrasta sistema lineal.** Resuelve A=[2 1;1 1], b=[7;4] mediante división izquierda. Comprueba A*x=b y compara con la variante x=[2;2]. Cambia b a [8;5].

**Aceptación:** Entrega soluciones y residuos por posición; explica por qué verificar solo la segunda ecuación puede fallar.

#### 3 · Difícil

**Entrega un informe.** CSV UTF-8 con Tiempo,Potencia y filas 0,2; 1,4; 3,6. Importa, grafica potencia en función de tiempo, calcula energía aproximada con trapz. Regla: informe alerta si alguna potencia supera 5 estrictamente. Repite con última potencia igual a 5 y luego 4. Mide tiempo con timeit solo si MATLAB está disponible; no inventes medición.

**Aceptación:** Entrega datos, gráfica o pares, energía, alerta de los tres estados, defecto deliberado, corrección y estado real de ejecución.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica qué caso revela cada defecto y qué evidencia falta.
- 24 h: diferencia absoluta máxima de [3 6] frente a [5 5], tolerancia 2.
- 7 días: sistema A=[1 1;2 1], b=[5;8], verifica ambas filas.
- 30 días: t=[0 2 5], v=[1 3 5], alerta >5; prepara informe y explica qué cambiar para probar la alerta.

[Ver pistas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

**Cierre editorial de la guía:** conserva el informe y los tres niveles de práctica; no equivale a acreditar competencia profesional. Si fallas una capacidad, retoma el [módulo 4](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) y rectifica antes de repetir.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2027-01-01.md); evaluación de estudiantes pendiente.

Fuentes:  [all](https://www.mathworks.com/help/matlab/ref/all.html) · [abs](https://www.mathworks.com/help/matlab/ref/abs.html) · [mldivide](https://www.mathworks.com/help/matlab/ref/mldivide.html).

[← Capítulo 17](17-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Fin del recorrido editorial** · [Volver a la portada](../README.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
