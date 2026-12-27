# 06 · Rectifica tu solución

[Capítulo](../capitulos/06-reutiliza-un-calculo-con-un-modulo.md) · [Pistas](06-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Producto</summary>

Debe devolver 18. Si no se reconoce el nombre, verifica Import-Module mediante ruta propia; no cambies el perfil ni políticas.

</details>

<details>
<summary>Intermedia · Límite</summary>

12 y rechazo. No conviertas el error en 0, pues cantidad 0 incumple. Ensaya además cantidad 1 con precio 0 para distinguir.

</details>

<details>
<summary>Difícil · Nombre</summary>

2,12,rechazo; Get-Command reconoce el nombre nuevo. Si funciona nombre antiguo pero no nuevo, verifica función y Export-ModuleMember. Evita cambios de perfil.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

`Get-TotalCompra -Cantidad 5 -Precio 6` da 30. Cantidad 0 debe provocar un error de validación, no devolver 0.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
