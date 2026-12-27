# 17 · Resuelve tu primer conflicto de edición

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras ramas, diff y acuerdo.

Conflicto surge cuando Git no combina cambios automáticamente; marcadores delimitan versiones; resolución exige acuerdo de contenido.

**Predice antes de comprobar:** Predice qué conservar cuando datos se complementan.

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

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** el aviso de conflicto se resolvió, la comparación refleja el texto acordado y `main` no recibió ningún cambio. Si solo leíste, explica en qué rama se guardaría la resolución.

</details>

[GitHub Docs: resolver conflictos de texto en el navegador](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/resolving-a-merge-conflict-on-github)

[← Capítulo 16](16-plantilla-para-reportar-errores.md) · [Volver al índice](../README.md)

## Tres retos independientes

En reto fácil ambas ramas editaron la hora de 10 a 12:00 y ese es el acuerdo. Intermedio: base Sala A Hora 12; propuestas Sala B y Hora 13. Difícil: Hora 11 frente a Hora 12 sin acuerdo.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Dos listas cambian hora a la misma acordada. **Aceptación:** Representa ambas propuestas y el contenido acordado, sin conservar marcadores de edición.

### Intermedia · transfiere

Combina sala B y hora 13 de ramas distintas según acuerdo. **Aceptación:** Muestra la sala y la hora en el contenido final y verifica cada aportación frente al acuerdo.

### Difícil · decide

Dos horarios incompatibles sin acuerdo; explica por qué estado no basta. **Aceptación:** Identifica los valores incompatibles y la decisión pendiente; explica por qué todavía no hay condición válida de fusión.

**Diagnóstico:** Si quedan marcadores visibles o acuerdo ambiguo, no fusionar.

[Pistas graduales](../practicas/17-pistas-3-0.md) · [Rectifica tu solución](../practicas/17-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Dos ramas cambian horario a 15:00 acordado; construye línea final sin marcadores.
- 7 días: Rama A sala Norte, B hora 18:00, acuerdo ambos; conserva dos aportes.
- 30 días: Ramas A y B proponen salas incompatibles y no hay acuerdo, aunque check verde. Explica por qué detenerte.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 17–18](../EVALUACION-ACUMULATIVA.md#tramo-17-18). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 18](18-comprueba-antes-de-fusionar.md).
