# 12 · Pistas

[← Capítulo](../capitulos/12-crea-una-cuenta-con-acceso-de-lectura.md)

La cuenta y los permisos son diferentes. El objeto pertenece a una base concreta. Una conexión cifrada no concede acceso a tablas.

Intenta escribir primero tu decisión y el resultado esperado. [Rectifica tu solución](12-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

GRANT SELECT ON base.tabla TO cuenta limita lectura al objeto; REQUIRE SSL exige transporte cifrado pero no verifica solo identidad; SHOW GRANTS muestra concesiones.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una cuenta de informes puede consultar inventario interno si solo tiene permiso de catálogo? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Describe el permiso mínimo para catálogo y prueba positiva. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: GRANT SELECT ON base.tabla. Completa solo los nombres y valores del caso.
- Intermedia: Cuenta segunda separada. Comprueba que el primer caso sigue siendo válido.
- Difícil: Pruebas positiva y negativa no administrativas. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
