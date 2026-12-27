# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Solo A; proyección escalar no registra entidades de ese contexto.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Siembra las tres fichas. En el segundo using usa db.Fichas.Where(f => f.Cantidad >= 3).Select(f => f.Titulo).OrderBy(t => t).ToList(); imprime directamente fila y reporte.Count. Esperamos Mesa, Silla y 2, con cero entidades seguidas. En la consulta normal del último contexto esperamos tres filas y tres entidades seguidas; AsNoTracking devuelve tres filas pero registra cero.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dos títulos; contexto proyección y sin seguimiento tienen 0 entradas Ficha, consulta normal 3; no SaveChanges en lectura.

**Diagnóstico orientativo:** AsNoTracking devuelve entidades pero se cree que impide escrituras: distingue seguimiento de permisos; verifica contexto antes de cambiar.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
