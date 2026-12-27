# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-intercambia-datos-json-y-xml.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

Ambas conservan Papel y 8 con la configuración del ejemplo; representa datos, no instancia original.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

Declara [DataMember] public string Unidad { get; set; } y cambia el objeto inicial a new Ficha { Nombre = "Marcadores", Cantidad = 3, Unidad = "caja" }. Agrega Console.WriteLine(copia.Unidad); en cada bloque después de Cantidad. Se esperan Marcadores, 3, caja en ambas copias. Si retiras DataMember, la propiedad no forma parte de ese contrato JSON y su valor queda null al recuperar JSON; XML aún la incluye porque es pública y tiene lectura y escritura.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

JSON DataContract omite miembro sin atributo en clase DataContract; XML puede conservar propiedad pública; revisar las dos copias recuperadas.

**Diagnóstico orientativo:** Una propiedad desaparece en JSON: inspecciona atributos de contrato y deserialización, no edites el archivo a mano.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
