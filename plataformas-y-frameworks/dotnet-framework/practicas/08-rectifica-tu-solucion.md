# 08 · Rectifica tu solución

[← Capítulo](../capitulos/08-intercambia-datos-json-y-xml.md) · [Pistas](08-pistas.md)

Declara [DataMember] public string Unidad { get; set; } y cambia el objeto inicial a new Ficha { Nombre = "Marcadores", Cantidad = 3, Unidad = "caja" }. Agrega Console.WriteLine(copia.Unidad); en cada bloque después de Cantidad. Se esperan Marcadores, 3, caja en ambas copias. Si retiras DataMember, la propiedad no forma parte de ese contrato JSON y su valor queda null al recuperar JSON; XML aún la incluye porque es pública y tiene lectura y escritura.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
