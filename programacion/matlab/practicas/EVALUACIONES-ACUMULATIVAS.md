# Evaluaciones acumulativas · MATLAB desde cero

[← Capítulos](../capitulos/README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Resuelve con un archivo o esquema propio, antes de abrir [criterios de rectificación](EVALUACIONES-RECTIFICACION.md). Combina los conceptos de cuatro capítulos; entrega casos ejecutados o predicciones claramente marcadas, un error diagnosticado y explicación de tus decisiones.

<a id="modulo-1"></a>

## Módulo 1

[Regresar al capítulo 04](../capitulos/04-decisiones-y-ciclos.md) · [Refuerzo desde 01](../capitulos/01-entorno-y-primer-calculo.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-1) · [Continuación recomendada](../capitulos/05-funciones-y-ayuda.md).


**Registro de despensa · capítulos 01–04**

Construye matriz de cantidades [3 0;2 4] y precios [5 6;7 2]. Recupera cantidad fila 2 columna 2, calcula importe por celda, cuenta cantidades menores que 3 con ciclo. Cambia solo la fila 1 columna 2 a 3 (umbral exacto); vuelve a calcular importes y conteo. El conteo debe bajar; si dejas el valor anterior o usas <= en lugar de <, los casos lo detectarán.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

<a id="modulo-2"></a>

## Módulo 2

[Regresar al capítulo 08](../capitulos/08-graficas-2d-y-subgraficas.md) · [Refuerzo desde 05](../capitulos/05-funciones-y-ayuda.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-2) · [Continuación recomendada](../capitulos/09-transformaciones-imagenes-y-graficos-3d.md).


**Asistencia de talleres · capítulos 05–08**

Define una función para importe por cantidad y precio. Con solicitudes [2 3 3 7] y confirmadas [3 7 9] obtén máscara y coincidencias únicas; multiplica duraciones [10 20 5] por costos [2 1 3] con ciclo y vector. Grafica original e importe en dos paneles, con índices y unidades; verifica que la función devuelve 20 para (10,2) y 0 para (0,3). Añade 2 a confirmadas y cambia duración tercera a 0: vuelve a obtener máscara e importes y compara ambos métodos. Conserva la solicitud repetida.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

Vuelve a resolver un caso del módulo en 7 días y uno nuevo en 30 días. No se declara dominio profesional o aprendizaje demostrado hasta evaluación real.

**Evaluación acumulativa:** utiliza la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) de 100 puntos; 80 es un umbral orientativo solo si se cumplen los requisitos esenciales. Registra autonomía formativa por separado (0–4) y entorno pendiente; una nota no reemplaza prueba independiente.

<a id="modulo-3"></a>

## Módulo 3

[Regresar al capítulo 12](../capitulos/12-fourier-y-ecuaciones-diferenciales.md) · [Refuerzo desde 09](../capitulos/09-transformaciones-imagenes-y-graficos-3d.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-3) · [Próximo tramo 13](../capitulos/13-archivos-agrupacion-y-datos-grandes.md).

**Laboratorio de flujo · capítulos 09–12.** Una estación registra puntos en un gráfico, dos contadores y una señal. Transforma el vector columna [2; -3] con matriz [0 -1;1 0]; después cambia el punto a [-2;3]. Resuelve A=[2 1;1 3], b=[7;11] y verifica ambas ecuaciones; luego b=[9;7]. Con t=[0 2 5] y caudal [4 0 6] estima en 1 y calcula litros hasta 5; repite si t=[0 1 5]. Para Fs=4 y N=4 compara [2 0 -2 0] con [2 -2 2 -2], da índice y frecuencia dominante. Para el contador y(0)=4, tasa 3 hasta minuto 2 y luego en un segundo ensayo tasa -1, da ambos estados finales (tolerancia 0.001).

**Entregable esencial:** cinco comprobaciones con cálculos o predicciones y código si hay entorno; incluye los dos casos por operación y unidades; no aceptar transformación con signos invertidos, uso de un único sistema, separación temporal fija ni índice como Hz. Justifica decisiones y conserva estados del entorno. Ayuda permitida: documentación de funciones (no la clave). Repite después del cierre: 24 h contrasta área con t=[0 2 4], q=[3 1 5]; 7 días prueba el punto [1;4] con la matriz de giro; 30 días compara señal constante [2 2 2 2] con contador inicial 2 de tasa cero, justifica decisiones distintas.

Si te atascas, usa las [pistas graduales del módulo 3](EVALUACIONES-PISTAS.md) una por una y registra la ayuda.

Aplica los siete criterios discretos de la rúbrica y el umbral orientativo 80/100 además de todos los esenciales; registra autonomía 0–4 por separado, no califiques ejecución faltante.

<a id="modulo-4"></a>

## Módulo 4 · Capítulos 13–15

[Regresar al capítulo 15](../capitulos/15-diagnostico-rendimiento-y-buenas-practicas.md) · [Refuerzo desde 13](../capitulos/13-archivos-agrupacion-y-datos-grandes.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-4) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-4) · [Continuación](../capitulos/16-practicas-faciles.md).

Una cooperativa guarda un CSV `salas.csv` con encabezado Sala,Cantidad y filas K,4; L,3; K,0; K,8. Crea tabla y agrupa conservando suma y cantidad de filas por sala. Utiliza el archivo Deposito.m del capítulo 14 para dos depósitos, iniciales K=2 y L=9, y agrega los totales por sala a sus objetos (sin compartir estado). Establece una alerta cuando litros >= 14. Comprueba tres objetos de 13,14,15 con assert; contrasta variante >14 y restaura. Decide si es necesaria una integración externa y cómo comparar tiempo de dos implementaciones que conservan el estado. Entrega tabla, estados, decisiones y pruebas separadas; sin MATLAB registra predicciones. Ayuda permitida: documentación de funciones, no clave. Repasos tras cierre: 24 h, filas K,0 y K,6; 7 días, objetos 5 y 7 agrega 2 al segundo; 30 días, alerta desde 5 prueba 4,5,6 y decide cuándo medir.

**Criterios esenciales:** resuelve cada caso indicado, incluye decisiones, caso defectuoso y restaurado, sin datos ocultos ni afirmaciones de ejecución no efectuada. Aplica rúbrica 80/100 orientativo más esenciales; registra autonomía 0–4 por separado y entorno.
