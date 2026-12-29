# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-dependencias-y-tipos-declarados.md) · [Capítulos](../capitulos/README.md)

Consulta después de intentar; los resultados previstos no son evidencia de aprendizaje real.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

0 y 8, contrato number→number. doble("4") debe ser incompatible; cambia a 5→10 y recompila.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

2,10,22 frente a 0,8,20; la prueba estática no detecta esa omisión. Repite 3→14.

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

7,0,-2; declaración string rechaza llamadas numéricas; implementación con suma da 13,10,8. Restaura ambas; reintenta (9,2)→7.

</details>

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: 0,9. 7 días: 6,13 frente a 4,11. 30 días: por ejemplo con 2 y retorno "2", typeof muestra string pese a declaración number; revisar implementación, firma y pruebas antes de aceptar.

</details>

**Nuevo intento:** cambia los datos como propone cada rectificación; vuelve a contrastar y anota el grado de ayuda.
