# 09 · Pistas

[← Enunciado](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md)

Cambia el argumento de EXECUTE. En la exportación cambia también el número de la condición y usa otro nombre de archivo para no sobrescribir la primera prueba.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

PREPARE fija SQL con parámetro $1; EXECUTE suministra valor; \copy actúa en el cliente, archivo CSV contiene encabezado y datos.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué estaciones superan un mínimo de tres plazas? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Ejecuta consulta preparada con mínimo 3. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: EXECUTE con mínimo nuevo. Completa solo los nombres y valores del caso.
- Intermedia: CSV con mismo WHERE y orden. Comprueba que el primer caso sigue siendo válido.
- Difícil: Archivo solo encabezado si consulta vacía. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
