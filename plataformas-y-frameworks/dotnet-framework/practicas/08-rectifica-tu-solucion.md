# 08 · Rectifica tu solución

[Capítulo](../capitulos/08-intercambia-datos-json-y-xml.md) · [Pistas](08-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Ficha</summary>

Papel/8 en ambos. Si solo inspeccionas fichero sin leerlo, falta cotejo de recuperación.

</details>

<details>
<summary>Intermedia · Unidad</summary>

Con atributo, ambos Marcadores/3/caja; sin atributo, JSON omite Unidad y al leer puede ser null, XML la conserva si propiedad pública serializable. Si el comportamiento difiere, revisa tipo de serializer.

</details>

<details>
<summary>Difícil · Cero</summary>

Cantidad 0 recuperada, Unidad aparece con atributo y se omite en JSON sin él; XML público la conserva según serializer del ejemplo. Registra valores efectivamente recuperados, no inventes pruebas.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
