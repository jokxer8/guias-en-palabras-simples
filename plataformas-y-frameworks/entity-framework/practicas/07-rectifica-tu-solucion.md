# 07 · Rectifica tu solución

[← Capítulo](../capitulos/07-aplica-migraciones-con-respaldo.md) · [Pistas](07-pistas.md)

Crea Inicial con Descripcion; guarda Mapa. Después del respaldo comprobado agrega public string Ubicacion { get; set; } y genera AgregaUbicacion. Debe añadir una columna opcional. Inspecciona el SQL entre Inicial y AgregaUbicacion. Tras aplicar solo al catálogo ficticio se espera Mapa y Ubicacion null. Si Down elimina una columna que ya tenga datos, esos valores se perderían. El respaldo se conserva; verificar su lectura no certifica restauración.

**Comprobación:** resultado esperado por revisión documental; ejecución pendiente.
