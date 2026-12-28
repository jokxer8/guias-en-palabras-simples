# 10 · Rectifica tu solución

[Capítulo](../capitulos/10-consulta-datos-con-ado-net-parametrizado.md) · [Pistas](10-pistas.md)

Modelos razonados; consulta después de intentar. No son registros de ejecución.

<details>
<summary>Fácil · Umbral</summary>

Mínimo 1: Cinta3, Papel1, Tinta5; 4: Tinta5. Si omites =, Papel desaparece del primer caso. Reponer >= y verificar ambas trazas. Nuevo límite 6: sin filas, no una fila de cantidad 0.

</details>

<details>
<summary>Intermedia · Cero y ausencia</summary>

Con 0 no hay filas; con 3 se recupera Cinta3. No imprimir cero como si fuera una fila. Verifica cambiando a 1, devuelve Papel1. >= devolvería filas en 0 y más filas en 3; los casos distinguen esa variante.

</details>

<details>
<summary>Difícil · Consulta de texto</summary>

Usa SqlDbType.NVarChar y Value variable nombreBuscado, SELECT Nombre, Cantidad FROM Material WHERE Nombre = @nombre ORDER BY Nombre. Cinta devuelve una fila, Cinta nueva ninguna. Si se ignora la variable o se fija Cinta en la consulta, ambas trazas muestran Cinta. Cambia solo el valor, revisa que Nombre sea filtro y repite con Tinta. No añadas comodines.

</details>

Registra tu autonomía y repite el nuevo caso antes de cerrar.
