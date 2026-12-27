# Rectificación de evaluaciones · MATLAB desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Revisar capítulo 04](../capitulos/04-decisiones-y-ciclos.md).

<details><summary>Revisión del caso Registro de despensa</summary>

Celda 4; importes [15 0;14 8] y conteo 2; al cambiar (1,2) a 3, importes [15 18;14 8] y conteo 1. .* combina celdas homólogas. Usar <=3 incluiría el 3 inicial y el nuevo 3: produciría 3 tanto antes como después. Usar * alteraría otras posiciones. Comprueba un contador reinicializado al volver a recorrer.

Para repetir, cambia matriz a [3 1;4 0] y consulta (1,2), compara los dos productos y cuenta <3. Registra evidencia observada o deja ejecución pendiente.

</details>

<a id="modulo-2"></a>

## Módulo 2

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Revisar capítulo 08](../capitulos/08-graficas-2d-y-subgraficas.md).

<details><summary>Revisión del caso Asistencia de talleres</summary>

Coincidencias 3,7; máscara [0 1 1 1]. Importes [20 20 15], métodos iguales. La función retorna 20 y 0 para las parejas propuestas. Al confirmar 2, coincidencias únicas 2,3,7 y máscara [1 1 1 1]; al cambiar tercera duración a 0, importes [20 20 0]. Si empleas solo intersect perderías la segunda aparición de 3. Para cantidades, compara ciclo y .* posición a posición. Gráficas separadas con 3 índices y unidades distintas; máximos de importe en las dos primeras posiciones.

Para repetir, usa solicitudes [8 2 8], confirmadas [2 8], duraciones [0 5 7], costos [2 3 1]; contrasta máscara y ambos cálculos. Registra evidencia observada o deja ejecución pendiente.

</details>
