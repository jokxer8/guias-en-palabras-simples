# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-fourier-y-ecuaciones-diferenciales.md) · [Capítulos](../capitulos/README.md)

Consulta después de intentar; los resultados previstos no son evidencia de aprendizaje real.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

[0 4 0] índice 2, 1 Hz; [0 0 8] índice 3, 2 Hz. Reportar 2 Hz para índice 2 falla. Repite con escala mitad: frecuencia igual.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

8→20 y 8→4. Usar siempre tasa 3 falla al cambiarla. Repite tasa 0: 8 constante.

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

Constante [12 0 0] componente 0 Hz, alterna [0 6 0] 1 Hz. Depósito 6→8, tasa cero 6→6. Etiquetar 0 Hz como oscilación falla; reutilizar salida 8 al cambiar tasa tampoco. Repite señal [1 -1 1 -1] y tasa -0.5: 2 Hz y 4.

</details>

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: 2 Hz. 7 días: 10→4. 30 días: FFT [20 0 0] muestra componente constante, ode45 estado 5→5; uno es contenido de frecuencia y el otro solución temporal.

</details>

**Nuevo intento:** cambia los datos como propone cada rectificación; vuelve a contrastar y anota el grado de ayuda.
