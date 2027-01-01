# 16 · Prácticas fáciles

[← Capítulo 15](15-diagnostico-rendimiento-y-buenas-practicas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)

**Meta:** Combinar cálculos, selección de celdas, condiciones y funciones simples sin copiar el caso guiado.

### Antes de continuar

Repasa [01](01-entorno-y-primer-calculo.md) a [05](05-funciones-y-ayuda.md); realiza estas prácticas finales en archivos nuevos o papel. No necesitas tablas, clases ni módulos posteriores.

## Antes de escribir

Un pequeño almacén quiere verificar cantidades de dos productos. Reutilizamos conceptos de fundamentos: una matriz tiene filas y columnas, MATLAB empieza en índice 1; `.*` multiplica celdas correspondientes; `if` actúa solo cuando la condición se cumple, `for` repite sobre índices. Una función devuelve un dato que otra operación puede reutilizar. No confundas la cantidad leída con el importe calculado. En esta práctica final fácil no introducimos comandos nuevos: la dificultad es decidir cuáles usar y justificar el resultado.

## Del ejemplo a una hipótesis

**Predice primero:** Si las cantidades son [1 0;2 3] y los precios [4 7;3 2], predice el importe de (2,1) y la matriz de importes.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
q = [1 0;2 3];
p = [4 7;3 2];
disp(q(2,1)*p(2,1))
disp(q.*p)
~~~

El importe de (2,1) es 6; matriz [4 0;6 6]. Cambia q(2,1) a 0 y predice [4 0;0 6]. Si intercambias los índices (1,2) leerás otro producto: compara las coordenadas. Un cálculo pequeño no exige clase ni tabla.

![Prácticas fáciles: Datos — Filas y columnas · Decisión — Elegir operación · Evidencia — Celda y matriz](../assets/mapa-16.svg)

</details>

### Prácticas independientes

Anota predicción y resultado real o pendiente por separado; entrega una solución propia y justifica cómo detectaste errores.

#### 1 · Fácil

Puesto de cuadernos: q=[3 2;0 5], p=[2 7;4 3]. Obtén la cantidad (1,2), luego su importe, y la matriz de importes. Modifica q(2,1)=4.

**Aceptación:** Entrega ambos estados y demuestra qué celda cambia.

#### 2 · Intermedia

Una revisión de cajas contiene [3 0 4 2]. Cuenta por ciclo las cantidades estrictamente menores que 3. Cambia 0 por 3 y repite.

**Aceptación:** Entrega contador por paso; no incluyas el límite.

#### 3 · Difícil

Define función costo(unidades,precio) y calcula dos compras independientes (3,8) y (0,5); total de ambas. Cambia solo la segunda cantidad a 4.

**Aceptación:** Presenta archivo y llamadas; explica por qué cero produce cero.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica un fallo que puedas detectar con los datos.
- 24 h: Celda (2,1) de [2 4;7 0] y su importe con [1 2;3 4].
- 7 días: Cuenta <2 en [2 1 0 5]; cambia el 0 a 2.
- 30 días: Construye función importe y prueba (4,3), (0,9); luego decide qué función reutilizar para dos compras.

[Ver pistas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

**Práctica final fácil:** revisión de los capítulos 01–05; no abre otro módulo. Registra tus resultados antes de avanzar a [17](17-practicas-intermedias.md). Retoma la [evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) si fallan fundamentos.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2026-12-31.md); evaluación de estudiantes pendiente.

Fuentes: [Matrices](https://www.mathworks.com/help/matlab/learn_matlab/matrices-and-arrays.html) · [Funciones](https://www.mathworks.com/help/matlab/ref/function.html).

[← Capítulo 15](15-diagnostico-rendimiento-y-buenas-practicas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 17 · Prácticas intermedias](17-practicas-intermedias.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
