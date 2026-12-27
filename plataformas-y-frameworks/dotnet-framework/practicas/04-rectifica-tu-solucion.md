# 04 · Rectifica tu solución

[← Capítulo](../capitulos/04-organiza-datos-con-colecciones-tipos-y-linq.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

[4,7], 2; lista inicial permanece.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Con `new List<int> { 12, 3, 8, 1, 5 }` y `Where(cantidad => cantidad < 6).OrderBy(cantidad => cantidad)`, la consola debe mostrar 1, 3 y 5 en líneas separadas y Pendientes: 3. Al usar cantidad < 1 no habrá líneas de cantidades y Pendientes: 0. No se borró nada: el grupo original conserva los cinco elementos. Anota el resultado o la ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

[0,1,2], conteo 3; luego vacío, lista original no se borra; `Where`/`OrderBy`/`ToList`.

**Diagnóstico orientativo:** Se imprime lista original en vez de consulta: revisa variable usada al recorrer.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
