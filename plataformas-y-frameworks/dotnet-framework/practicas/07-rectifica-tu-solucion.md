# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

AB válida, A y ab inválidas si patrón `\A[A-Z]{2}\z` sin IgnoreCase.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Usa `value="\A[A-Z][0-9]{4}\z"` en el elemento add de App.config, con una sola barra invertida en cada ancla. C1234 produce True, True, True; CC1234 y c1234 producen False, False, True. Cada ejecución utiliza una caché distinta del proceso anterior.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Con patrón `\A[0-9]{3}\z`, solo 123 cumple; tras quitar caché consulta no recupera; no es persistencia.

**Diagnóstico orientativo:** Código válido no se recupera: comprueba primero patrón y luego clave/caducidad de caché.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
