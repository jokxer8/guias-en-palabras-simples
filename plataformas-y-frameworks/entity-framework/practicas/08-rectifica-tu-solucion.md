# 08 · Rectifica tu solución

[Capítulo](../capitulos/08-consulta-proyecta-y-distingue-seguimiento.md) · [Pistas](08-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Escalar</summary>

A únicamente; 0 entidades nuevas rastreadas si se proyectan escalares sobre contexto limpio. No cuenta como permiso de escritura limitado.

</details>

<details>
<summary>Intermedia · Umbral</summary>

Mesa,Silla, recuento 2 y seguimiento 0 al proyectar; otro contexto consulta normal de tres entidades registra 3. Una consulta normal reutilizada contaminaría el recuento.

</details>

<details>
<summary>Difícil · Seguimiento</summary>

B,C; proyección 0, normal filtrada 2, AsNoTracking filtrada 0. Si crees que no permite escribir, refútalo por distinción de permisos/seguimiento, no pruebes escrituras. No uses contexto compartido.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
