# 07 · Rectifica tu solución

[Capítulo](../capitulos/07-aplica-migraciones-con-respaldo.md) · [Pistas](07-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Opcional</summary>

Filas se conservan al agregar una columna nullable; al retirarla se pierden sus valores. Reversión de esquema no sustituye respaldo.

</details>

<details>
<summary>Intermedia · Respaldo</summary>

Up agrega nullable, Descripcion Mapa permanece; Down quita Ubicacion. No apliques si no verificaste restauración y script previsto.

</details>

<details>
<summary>Difícil · Eliminación</summary>

Dos filas tras Up correcto y columna opcional; ninguna columna previa eliminada. Si observas DropColumn, no ejecutes; regenera en laboratorio y compara script. Sin restauración, no declarar completado.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
