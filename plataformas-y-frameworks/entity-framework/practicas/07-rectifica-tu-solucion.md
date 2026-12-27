# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-aplica-migraciones-con-respaldo.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Up agrega columna; Down puede eliminarla y perder valores; no ejecutar sin respaldo.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Crea Inicial con Descripcion; guarda Mapa. Después del respaldo comprobado agrega public string Ubicacion { get; set; } y genera AgregaUbicacion. Debe añadir una columna opcional. Inspecciona el SQL entre Inicial y AgregaUbicacion. Tras aplicar solo al catálogo ficticio se espera Mapa y Ubicacion null. Si Down elimina una columna que ya tenga datos, esos valores se perderían. El respaldo se conserva; verificar su lectura no certifica restauración.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Dos filas deben permanecer, nueva propiedad inicialmente null si aplicable; si restauración o revisión no es posible, no aplicar.

**Diagnóstico orientativo:** La migración genera una eliminación inesperada: detente, inspecciona diferencias y verifica respaldo; no apliques por cuota.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
