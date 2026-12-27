# 12 · Pistas

[Capítulo](../capitulos/12-separa-roles-privacidad-y-operacion.md)

La vista de almacén solo presenta las dos columnas necesarias. La prueba negativa revisa la tabla original desde una cuenta de acceso limitado, no desde una cuenta administradora.

Anota tu predicción antes de consultar la [solución](12-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

VIEW define consulta; rol recibe permisos específicos; cuenta administradora no sirve para demostrar rechazo.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Puede una aplicación que oculta columnas proteger datos si la cuenta tiene acceso a la tabla? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña vista con código y existencias. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: CREATE VIEW solo columnas necesarias. Completa solo los nombres y valores del caso.
- Intermedia: Permiso SELECT solo vista. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comprobar rol y propiedad ante permiso inesperado. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
