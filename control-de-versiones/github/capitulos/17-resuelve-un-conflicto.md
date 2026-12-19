# 17 · Resuelve tu primer conflicto de edición

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** [04: ramas y pull requests](04-ramas-y-pull-requests.md) y [14: revertir](14-revertir-un-cambio.md).

**Meta:** Comparar dos cambios sobre la misma línea sin tocar la rama principal. **Tiempo estimado:** 15 minutos.

Dos ramas pueden partir del mismo texto, hacer ediciones válidas por separado y aun así no poder unirse automáticamente. **Resolver** no es elegir al azar un lado: es acordar qué debe quedar y revisar el resultado en la propuesta.

## 1. Crea un conflicto en un lugar seguro

- **¿Por qué?** Si dos ramas cambian la misma línea de forma incompatible, Git no sabe qué versión conservar.
- **¿Para qué?** Para aprender a decidir el resultado sin poner en riesgo el repositorio principal.
- **¿Cómo?** Crea dos ramas privadas desde la misma versión de un archivo desechable y cambia la misma línea en cada una.
- **¿Cuándo usarlo?** Para practicar antes de encontrar un conflicto real, o para entender por qué GitHub bloquea una fusión.

1. En tu repositorio privado `mi-primer-proyecto`, crea la rama `practica17-base` desde la rama predeterminada. En esa rama, crea `color-practica.md` con una única línea: `Color: gris`. Guarda el cambio en **esa rama**, no en `main`.
2. Estando en `practica17-base` con ese archivo guardado, crea desde ella `practica17-propuesta`. Las dos ramas deben empezar con `Color: gris`.
3. En `practica17-base`, reemplaza solo esa línea por `Color: azul`. Guarda en `practica17-base`.
4. Cambia a `practica17-propuesta`. Allí reemplaza la misma línea por `Color: verde` y guarda en `practica17-propuesta`.
5. Abre un pull request interno con **base: `practica17-base` → compare: `practica17-propuesta`**. Si la base muestra `main`, corrígela antes de seguir. Busca el aviso de conflicto.

![Maqueta: misma línea, dos versiones. Rama base → Color: azul → Rama propuesta → Color: verde.](../../../assets/interfaz/17-1-resuelve-un-conflicto.svg)

## 2. Elige el texto y revisa qué cambió

- **¿Por qué?** Resolver un conflicto no significa aceptar automáticamente la rama con el cambio más reciente.
- **¿Para qué?** Para conservar el texto acordado y evitar que queden marcas de edición en el archivo.
- **¿Cómo?** En **Resolve conflicts**, deja solo el resultado elegido, marca el archivo como resuelto y revisa **Files changed**.
- **¿Cuándo usarlo?** Cuando el conflicto sea de líneas de texto y GitHub permita resolverlo en el navegador.

1. Abre **Resolve conflicts**. GitHub separa ambas versiones con marcas que empiezan por `<<<<<<<`, `=======` y `>>>>>>>`.
2. Para esta práctica, deja **una sola línea**: `Color: verde`. Quita la alternativa azul y todas las marcas. Pulsa **Mark as resolved** y **Commit merge**. Ese botón incorpora la base a la **rama de la propuesta** para resolver el conflicto; no fusiona el pull request en la base.
3. Revisa **Files changed**: la línea azul debe cambiar a verde y no deberían aparecer otros archivos. Confirma también la rama de destino y **deja el pull request abierto** para el capítulo 18.

![Maqueta: compara antes de guardar. Quita las marcas → Color: verde → Revisa Files changed → No fusiones todavía.](../../../assets/interfaz/17-2-resuelve-un-conflicto.svg)

**Si falta el botón:** el editor web solo resuelve determinados conflictos de texto. En esta práctica, comprueba primero que ambas ramas partieron de gris y que guardaste cada cambio en su propia rama. Si el editor está restringido, no cambies permisos ni reglas para seguir: haz la comprobación como lectura.

**Ponlo a prueba:** Antes de abrir el editor, apunta qué color corresponde a cada rama y cuál acordaste conservar. Explica por qué guardar la resolución en la rama de la propuesta no cambia por sí solo `main`.

**Comprueba:** el aviso de conflicto se resolvió, la comparación refleja el texto acordado y `main` no recibió ningún cambio. Si solo leíste, explica en qué rama se guardaría la resolución.

[GitHub Docs: resolver conflictos de texto en el navegador](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)

[← Capítulo 16](16-plantilla-para-reportar-errores.md) · [Volver al índice](../README.md)

[Siguiente: capítulo 18 →](18-comprueba-antes-de-fusionar.md)
