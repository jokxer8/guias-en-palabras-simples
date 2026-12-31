# 16 · Rectifica tu solución

[Capítulo](../capitulos/16-conoce-interoperabilidad-y-extensibilidad.md) · [Pistas](16-pistas.md)

Conserva tu predicción antes de comparar. Anota error, causa, corrección, comprobación y autonomía.

## Fácil · Elige por ficha

<details>
<summary>Solución razonada y contraste</summary>

A candidato (aún prueba pendiente); B destino no; C x86 no para proceso x64; D origen no verificado. Si aceptas por nombre o plataforma sola, D/B pasarían. Repite A x86 frente a proceso x64 y revisa requisitos; AnyCPU necesitaría revisar dependencias.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Intermedia · Inspecciona sin invocar

<details>
<summary>Solución razonada y contraste</summary>

Boolean, Decimal, Int64. Enumerar métodos no permite ejecutarlos sin contrato. Si predices long→Int32, confundes tamaños; consulta metadatos o documentación. Repite typeof(short)→Int16.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>

## Difícil · Extensión con contrato

<details>
<summary>Solución razonada y contraste</summary>

TEXTO y RESUMEN despachan a objetos conocidos; ARCHIVO/vacío/texto se rechazan. Usar valor recibido para cargar una clase viola lista permitida. Repite con RESUMEN y RESUMEN con espacio final: segundo rechazo. Alternativa diccionario local de implementaciones con comparación ordinal exacta.

**Rectificación:** registra el resultado del reintento y si lo lograste sin ayuda.

</details>
