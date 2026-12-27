# 11 · Prácticas fáciles: comprueba pasos y resultados

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-elige-una-estrategia.md) · [Siguiente →](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras acumulador, límite y posiciones.

Una tabla de trazas registra estado tras cada paso; cada criterio prueba una regla, no solo una salida.

**Predice antes de comprobar:** Predice qué traza distingue un error de límite de uno de posición.

![Lee los datos → predice el resultado → recorre los pasos](../assets/11-recorrido.svg)

## Antes de seguir

Antes de abrir las soluciones, prepara tres columnas: **dato leído**, **estado que llevas** y **decisión**. Recupera el acumulador del capítulo 03 (un valor que vas actualizando), la posición de la búsqueda del 06 y el tramo ordenado del 07. En cada reto, explica qué columna te permitió detectar el primer error.

## ¿Por qué?
Una tabla pequeña a mano ayuda a encontrar el primer paso donde te desvías.

## ¿Para qué?
Comprobar una regla antes de traducirla a código.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### A1 · Cuentas de una venta
Para precios [12, 8, 20], suma con un acumulador y aplica 5 de descuento si el total es como mínimo 40. Escribe entradas, pasos y salida; prueba también [39] y [41].

### A2 · Busca una ficha
En ["luz", "red", "sonido"], busca «red» y «video». Usa posiciones desde cero y cuenta comparaciones.

### A3 · Ordena y compara
Inserta los valores de [8, 3, 5, 9, 1] para ordenarlos; luego busca 8 con búsqueda binaria y compara con la búsqueda lineal en la lista ordenada. Cuenta solo elementos examinados.

## ¿Cuándo usarlo?
Cuando conoces los conceptos, pero todavía no puedes explicar cómo salió un resultado.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[Python: búsqueda por bisección](https://docs.python.org/es/3/library/bisect.html)

## Tres retos independientes

Trabaja en papel; no necesitas programar. Usa datos indicados y registra entradas, pasos y salida. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Suma [3,9,4] desde 0. **Aceptación:** Escribe el acumulador después de cada precio y su salida final.

### Intermedia · transfiere

Busca «A» en [B,A,A] desde cero, y «C». **Aceptación:** Traza posiciones y comparaciones para ambas consultas y distingue el contrato de ausencia.

### Difícil · decide

Ordena [6,1,6,2] y busca 2 lineal/binaria; justifica preservación del duplicado. **Aceptación:** Conserva los duplicados en la lista ordenada y documenta el número de visitas de cada búsqueda con el mismo objetivo.

**Diagnóstico:** Si resultado difiere, localiza primer estado divergente antes de reescribir.

[Pistas graduales](../practicas/11-pistas-3-0.md) · [Rectifica tu solución](../practicas/11-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Suma [8,2,7] desde cero y anota estados.
- 7 días: Busca B en [C,B,B] y D; luego ordena copia conservando ambos B.
- 30 días: Ordena [4,1,4,3] y busca 3 por ambos métodos; registra número de visitas y duplicados.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 12](12-practicas-intermedias-combina-busqueda-orden-y-pruebas.md).
