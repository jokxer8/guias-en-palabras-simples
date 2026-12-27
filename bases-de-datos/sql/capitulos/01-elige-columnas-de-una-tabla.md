# 01 · Elige columnas de una tabla

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Elegir qué mostrar sin borrar el resto

Imagina el cartel de una biblioteca: por cada libro quieres mostrar el título y si se puede prestar, no el código interno. Hoy aprenderás a elegir columnas sin cambiar los datos. **Antes:** prepara una sesión y una tabla ficticia en [la preparación de SQLite](../PREPARA-TU-ENTORNO.md). Recuerda: una fila es un libro; una columna es un atributo de ese libro.

| id | titulo | disponible |
|---|---|---|
| 3 | Mapa de lluvia | No |
| 1 | Aves del barrio | Sí |
| 2 | El río cercano | Sí |

SELECT indica qué columnas quieres recibir; FROM indica la tabla de origen; ORDER BY pide un orden según una columna. Si no indicas dirección, se usa ASC (ascendente); DESC invierte la dirección. Una coma separa nombres de columnas y el punto y coma termina la instrucción. El orden de las columnas de SELECT es independiente del orden de las filas.

## ¿Por qué y para qué?

Exponer solo lo necesario reduce información innecesaria. Elegir columnas no elimina filas ni modifica la tabla. Si quieres esconder ciertas filas, necesitarás un filtro: lo estudiaremos después.

## ¿Cómo?

![Tabla → columnas elegidas → lista ordenada](../assets/01-recorrido.svg)

Predice qué dos encabezados verás y qué título aparecerá primero. Luego escribe en SQLite (no en la terminal del sistema):

~~~sql
SELECT titulo, disponible FROM libros ORDER BY id;
~~~

<details>
<summary>Contrasta después de anotar tu predicción</summary>

El resultado debe contener tres filas, dos columnas y orden de id 1, 2, 3. Puedes ordenar por id sin mostrarlo. Si no coincide, revisa una cosa a la vez: si aparece «no such table», comprueba que preparaste la tabla en esta misma sesión; si dice «no such column», revisa el nombre de la columna, no crees otra tabla. El indicador ...> suele señalar una instrucción incompleta; añade el punto y coma después de comprobarla.

</details>

Modifica únicamente el orden de las columnas en la selección y repite: predice qué cambia y qué no antes de ejecutarla.

## ¿Cuándo usarlo?

Cuando necesitas un listado con solo los atributos pertinentes. No uses SELECT para borrar o editar; tampoco prometas orden si no incluyes ORDER BY.

## Prácticas independientes

Para las tres, trabaja en la misma sesión ficticia. Escribe la consulta, predice el resultado (encabezados, cantidad de filas y primer título si es posible), ejecuta y conserva consulta + salida en un archivo de texto o en papel. No modifiques filas ni uses conceptos aún no enseñados. Si estás en lectura, indica ese modo.

| Nivel | Situación y objetivo | Criterio de aceptación |
|---|---|---|
| Fácil | Prepara el cartel de títulos: pide solo el título, en orden creciente de identificador. | Una columna, tres filas; no se muestran id ni disponibilidad. |
| Intermedia | El préstamo requiere ver disponibilidad y título en ese orden, empezando por el identificador mayor. | Dos columnas, tres filas, orden de id descendente. |
| Difícil | La persona encargada necesita dos informes: uno con códigos y títulos, otro con títulos y disponibilidad. Deben recorrer los libros en el mismo orden descendente. Explica cómo demostrar que la selección no cambió la base. | Dos consultas, mismo número y orden de filas; una evidencia adicional sin cambios de datos, explicación del porqué. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

### Autoevaluación y repaso

Marca si pudiste predecir los encabezados y el orden, resolver sin copiar y explicar por qué se conserva la tabla. Registra ayuda usada (sin ayuda / una pista / varias / solución / después de repetir).
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Inventario de libros 7/Atlas/sí, 2/Luna/no, 9/Río/sí: muestra únicamente títulos, de ID menor a mayor.
- **7 días:** Con esos mismos libros, compara SELECT disponible,titulo y SELECT titulo,disponible con ORDER BY id DESC. Cuenta filas sin borrar nada.
- **30 días:** Una biblioteca entrega dos informes de los mismos libros (solo título y solo disponibilidad). Elige columnas y orden; conserva tres registros y comprueba títulos al invertir el orden.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

**Validación:** ejemplo de la edición anterior ejecutado en SQLite 3.55.0 (filas y ambos órdenes); modificación editorial 3.0 contrastada con documentación oficial, ejecución de consultas documentada al cierre de este capítulo. Validación pedagógica pendiente.

[Referencia oficial](https://www.sqlite.org/lang_select.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Comprobación 3.0 (27/12/2026):** SQLite 3.55.0 en Linux, cinco consultas de la rectificación ejecutadas sobre la preparación exacta en memoria; cinco resultados correctos y los tres registros originales intactos. Las órdenes de consola no se ejecutaron en esta comprobación. Validación pedagógica pendiente.

**Siguiente, después de practicar:** [Capítulo 02](02-nombra-columnas-tipos-y-null.md).
