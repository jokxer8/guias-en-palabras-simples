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

<a id="modulo-3"></a>

## Módulo 3

[Regresar al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Revisar capítulo 12](../capitulos/12-fourier-y-ecuaciones-diferenciales.md).

<details><summary>Rectificación razonada, después del intento</summary>

Giros [3;2] y [-3;-2]. Resolver A\b da [2;3] para [7;11] y [4;1] para [9;7], sustituye cada fila. Estimación en 1 original 2; área 4+9=13 L. Con t=[0 1 5], instante 1 es medición 0; área 2+12=14. trapz(q) daría 5 independientemente del tiempo. FFT magnitudes [0 4 0] y [0 0 8]; índices 2 y 3, frecuencias 1 y 2 Hz. ODE 4→10 y 4→2. No basta que un giro funcione para un solo signo. Repaso: área 4+6=10; giro [-4;1]; FFT [8 0 0] componente constante, estado 2→2. Reintenta t=[0 3 5], q=[4 0 6]: área 6+6=12 y q(1)=8/3.

</details>

<a id="modulo-4"></a>

## Módulo 4

[Regresar al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-4) · [Revisar 15](../capitulos/15-diagnostico-rendimiento-y-buenas-practicas.md).

<details>
<summary>Rectificación razonada, después del intento</summary>

K suma 12 en tres filas, L suma 3 en una; depósitos K=14 y L=12 tras guardar retornos. Alertas 13,14,15: false,true,true; > falla en 14. Sin reasignación K seguiría 2, L 9. No se necesita MEX ni puerto; comprueba equivalencia antes de timeit. Repasos: K 6 y 2 filas; 5 y 9; alerta false,true,true. Reintenta filas K,1; L,2; K,3: K4 en dos filas, L2 en una, depósitos 6 y 11 si mismos iniciales; usa límite 6 para discriminar.

</details>
