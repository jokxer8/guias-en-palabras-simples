# Rectifica tu solución · 03

[← Capítulo 03](../capitulos/03-trabaja-con-texto-fechas-y-cultura.md)

Una solución toma `"  Papel blanco  ".Trim()`, crea `new DateTime(2027, 2, 14)` y declara `decimal precio = 4.25m;`. Con los patrones del capítulo, las líneas son `Papel blanco`, `2027-02-14`, `4,25` y `4.25`. Con cero deben terminar en `0,00` y `0.00`. La llamada ToString devuelve una cadena; precio sigue siendo decimal. Comprueba el destino Framework 4.8 y anota la salida real o ejecución pendiente.
