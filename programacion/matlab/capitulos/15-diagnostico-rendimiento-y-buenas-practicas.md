# 15 · Diagnóstico, rendimiento y buenas prácticas

[← Capítulo 14](14-objetos-interfaces-mex-y-puertos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 16 · Prácticas fáciles](16-practicas-faciles.md)

**Meta:** Detectar un límite incorrecto con pruebas y medir rendimiento solo después de comprobar resultados.

### Antes de continuar

Retoma [decisiones](04-decisiones-y-ciclos.md), [funciones](05-funciones-y-ayuda.md) y [vectorización](07-vectorizacion.md). Usa una carpeta de práctica y MATLAB autorizado si existe; si no, conserva una tabla de predicciones sin inventar tiempos.

## Antes de escribir

Una escuela concede un descuento cuando una compra alcanza 8 unidades. Si el resultado para 8 es erróneo, acelerar el programa no ayuda. Diagnosticar significa localizar la causa con un caso pequeño. Una prueba de frontera comprueba valores inmediatamente debajo, iguales y encima del límite. `assert(condición,"mensaje")` detiene el script con ese mensaje si la condición es falsa; `==` compara, mientras `=` asigna. La coma separa argumentos. Guarda la regla en el archivo `descuento.m`: la función toma una cantidad entera no negativa y retorna una tasa entera en porcentaje. Solo con esos datos se aplican los ejemplos.

~~~matlab
function tasa = descuento(n)
    if n >= 8
        tasa = 10;
    else
        tasa = 0;
    end
end
~~~

El rendimiento es tiempo o recursos para una tarea, no corrección. `@()` crea una función sin argumentos que encapsula una llamada, como `@() descuento(8)`. `timeit` repite esa función y devuelve una mediana de segundos. Primero verifica la regla, luego compara dos implementaciones equivalentes en el mismo entorno. No inventes segundos ni interpretes una única medida como garantía. El depurador permite pausar en una línea y observar variables sin alterar la regla. Finanzas (porcentaje o interés) y paralelismo (repartir trabajo independiente) son panoramas: no uses cálculos para decisiones financieras reales ni supongas herramientas adicionales; no uses funciones no documentadas.

## Del ejemplo a una hipótesis

**Predice primero:** Predice las tasas para 7, 8 y 9. ¿Qué caso distingue >= de >?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
assert(descuento(7) == 0,"Debajo del límite")
assert(descuento(8) == 10,"En el límite")
assert(descuento(9) == 10,"Sobre el límite")
t = timeit(@() descuento(8));
disp(t)
~~~

Las tasas previstas son 0,10,10; ninguna aserción debe fallar. Cambia >= por > en el archivo: falla la segunda prueba, aunque 7 y 9 pasan. Restaura y ejecuta de nuevo. El tiempo t es una medición del entorno, no una constante. Si MATLAB no reconoce la función, comprueba carpeta y nombre del archivo primero. Si falla el caso de frontera, inspecciona n y la condición antes de modificarla.

![Diagnóstico, rendimiento y buenas prácticas: Predicción — 7, 8, 9 · Prueba — Comparar tasas · Medición — Solo si pasa](../assets/mapa-15.svg)

</details>

### Prácticas independientes

Anota predicción y resultado real o pendiente por separado; entrega una solución propia y justifica cómo detectaste errores.

#### 1 · Fácil

Un comedor ofrece 5% desde 12 platos. Escribe tasa(n) y pruebas para 11,12,13. Cambia la condición por su variante estricta.

**Aceptación:** Entrega tasas y caso que detecta el defecto; restaura y repite.

#### 2 · Intermedia

Se proponen dos cálculos para v=[2 0 5]: multiplicar por 3 cada elemento con for o mediante v.*3. Compara todas las posiciones; repite con [1 4 0]. Si tienes MATLAB, mide ambos utilizando funciones sin impresión interna; si no, bosqueja el protocolo.

**Aceptación:** No comparar solo suma; no inventar medición.

#### 3 · Difícil

Un script de reserva admite 0 a 6 plazas inclusive. Dos versiones: acepta n<=6 sin mínimo, o acepta n>=0 && n<=6. Determina resultados para -1,0,4,6,7. Decide cuál medir y qué hacer si sus tiempos son parecidos.

**Aceptación:** Justifica el caso discriminante y una elección sin optimizar a ciegas.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica un fallo que puedas detectar con los datos.
- 24 h: Descuento desde 4: prueba 3,4,5 para tasa 6%.
- 7 días: Para [2 1 0] compara multiplicar por 4 y sumar solo al final; registra posiciones.
- 30 días: Un contador admite hasta 4 inclusive y desde 1: diseña caso negativo, borde e interior; explica por qué antes de medir.

[Ver pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Cierre del módulo 4 (13–15):** [Evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4) · [Pistas](../practicas/EVALUACIONES-PISTAS.md#modulo-4) · [Rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-4) · [Refuerzo desde 13](13-archivos-agrupacion-y-datos-grandes.md) · [Continuación recomendada](16-practicas-faciles.md). Demuestra la combinación de los capítulos 13–15 sin clave; se permite documentación oficial. Si fallas un esencial, refuerza y reintenta. Consulta la rúbrica de 100 puntos.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2026-12-31.md); evaluación de estudiantes pendiente.

Fuentes: [assert](https://www.mathworks.com/help/matlab/ref/assert.html) · [timeit](https://www.mathworks.com/help/matlab/ref/timeit.html).

[← Capítulo 14](14-objetos-interfaces-mex-y-puertos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 16 · Prácticas fáciles](16-practicas-faciles.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
