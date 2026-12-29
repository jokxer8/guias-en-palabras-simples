# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-genera-modelos-desde-una-base-y-usa-tipos-complejos.md) · [Pistas](11-pistas.md)

Modelos de razonamiento; consulta tras intentar. No certifican ejecución.

<details>
<summary>Fácil · Identidad frente a valor</summary>

3 entidades, 1 tabla, Piso 0: 11 y 13. Un modelo que usa Zona como identidad pierde una entidad. Corrige la clave Id y reintenta agregando (14,Sur,0): cuatro entidades y tres con Piso cero.

</details>

<details>
<summary>Intermedia · Compara mapeos</summary>

Id entero Key, Direccion contiene Calle string y Numero int, mapeo explícito y dos entidades. Si usa Calle de clave, colisionan. Corrige tipos y repite con (4,B,0): 0 sigue siendo entero.

</details>

<details>
<summary>Difícil · Elige ruta sin alterar origen</summary>

Detén conexión. Con copia, confirma destino/permisos, conserva EDMX, inspecciona tabla y correspondencias Id/Curso, dos filas distintas. Code First genera clases/configuración, no EDMX. SetInitializer(null) no bloquea escrituras explícitas; usa permisos de lectura. Reintenta con duplicación de Curso Y en Id 9/10 y conserva identidades.

</details>

Registra autonomía y reintenta con los nuevos datos.
