# 09 · Rectifica tu solución

[← Capítulo](../capitulos/09-transformaciones-imagenes-y-graficos-3d.md) · [Capítulos](../capitulos/README.md)

Consulta después de tu intento. Resultados previstos; la validación del entorno tiene su registro separado.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

P = [3 -1 0; 2 4 0], R = [0 -1; 1 0]; Q = R*P = [-2 -4 0; 3 -1 0]. Comprueba (3,2)→(-2,3), (-1,4)→(-4,-1) y origen. Si inviertes los signos obtienes giro horario, no el solicitado. Puedes comprobarlo también dibujando flechas en papel; repite con (2,-3).

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

C = [6 2 9; 4 8 1]. Figura imagen: figure; imagesc(C); colorbar; xlabel('Columna'); ylabel('Fila'); title('Mapa'); segunda figura: figure; surf(C); colorbar; xlabel('Columna'); ylabel('Fila'); zlabel('Lectura'); title('Altura'). Antes: máximo 9 (1,3), mínimo 1 (2,3). Después de C(2,1)=10, máximo 10 (2,1), mínimo igual. Transponer la matriz cambiaría índices y dimensiones, por eso la cuadrícula rectangular detecta esa confusión. Repite con 11 en (1,2); se verifica leyendo la tabla y no solo por colores.

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

La salida recibida multiplica x por 3 y y por 2, que son factores invertidos. El primer punto evidencia el error: se transformó (1,2) en (3,4). Usa T=[2 0;0 3], P=[1 4 0;2 -1 3], Q=T*P: [2 8 0;6 -3 9]. La regla satisface los tres casos; multiplicar todos los números por 2 también fallaría en y. Alternativa: multiplicar por separado primera fila por 2 y segunda por 3; debe dar la misma Q. Repite con (2,4) y (−2,0).

</details>

**Un intento nuevo sin consultar:** Gira (2,5) y (−3,1); compara con un giro horario. Anota evidencia y grado de ayuda.

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: (−5,2) y (−1,−3); giro horario (5,−2) y (1,3). 7 días: mayor 9 en (fila 1, col 2), menor 1 en (1,3); después mayor 12 en (2,1). 30 días: T=[3 0;0 1], Q=[6 -9 0;-1 4 5]; un giro cambia orientación, no escala solo x.

</details>
