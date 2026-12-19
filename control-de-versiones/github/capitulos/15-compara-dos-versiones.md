# 15 · Compara dos versiones

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](14-revertir-un-cambio.md) · [Siguiente →](16-plantilla-para-reportar-errores.md)

**Antes de empezar:** Conserva `v0.1.0`. Si no tienes la primera etiqueta, vuelve al 06 antes de preparar la segunda. Consulta: [06](06-tu-primera-release.md), [13](13-enlace-permanente.md).

**Meta:** Usar la etiqueta `v0.1.0` del capítulo 06 y un cambio de documentación en tu repositorio privado. **Tiempo estimado:** 12 minutos.

En esta comparación, **base** es el punto de partida y **compare** el punto al que llegaste. Las etiquetas del capítulo 06 permiten fijar ambos puntos aunque después se siga trabajando en `main`. Un `+` en el resultado indica que algo está en la versión posterior y no en la base.

## 1. Prepara dos puntos de referencia

**¿Por qué?** Una rama avanza. La etiqueta identifica el commit de una entrega concreta y te permite volver a esa foto del proyecto.

**¿Para qué?** Para separar lo que ya se entregó de lo que vino después.

**¿Cómo?** En [tu primera Release](06-tu-primera-release.md) usaste `v0.1.0`. Abre esa etiqueta y confirma que el archivo `notas-version.md` todavía no existe en esa revisión. En la rama principal de `mi-primer-proyecto`, agrega ese archivo con una línea de práctica: «Esta versión incluye notas de uso». Guarda el cambio. Desde **Releases**, crea una versión de práctica con `v0.1.1` apuntando a la rama que contiene el archivo; no uses una etiqueta existente ni muevas `v0.1.0`. Antes de seguir, abre `v0.1.1` y confirma que sí contiene el archivo. Si ya usaste `v0.1.1`, elige una etiqueta nueva y reemplázala en la comparación.

**¿Cuándo usarlo?** Cuando quieres revisar dos entregas sin mezclar cambios que llegaron después.

![Maqueta: v0.1.0; Sin notas-version.md; Etiqueta de la primera entrega; v0.1.1; Con notas-version.md; Etiqueta posterior al cambio.](../../../assets/interfaz/15-1-compara-dos-versiones.svg)

## 2. Lee la comparación en el sentido correcto

**¿Por qué?** Si inviertes las etiquetas, un archivo nuevo puede parecer eliminado.

**¿Para qué?** Para escribir notas de versión basadas en los archivos y no solo en el título de los commits.

**¿Cómo?** Abre la página principal de tu repositorio de práctica. Añade `/compare/v0.1.0...v0.1.1` al final de su URL, sin texto después del nombre del repositorio antes de `/compare/`. Comprueba en la página que **base** sea la etiqueta anterior y **compare**, la posterior. En los archivos cambiados, busca `notas-version.md`: debe salir como añadido. Entre dos etiquetas pueden aparecer otros cambios ya incorporados; no los borres. Distingue cuál es el archivo de esta práctica. Aquí las etiquetas están en la misma secuencia de la rama principal; no uses este ejemplo para sacar conclusiones sobre ramas divergentes.

**¿Cuándo usarlo?** Antes de explicar qué se entregó, revisar una regresión o enviar a alguien un resumen de cambios.

![Maqueta: Base · v0.1.0; Punto de partida; La versión anterior; Compare · v0.1.1; + notas-version.md; La versión posterior.](../../../assets/interfaz/15-2-compara-dos-versiones.svg)

**Ponlo a prueba:** Antes de abrir la comparación, decide qué signo esperas para `notas-version.md`. Explica cómo cambiaría tu lectura si intercambiaras las etiquetas por error.

**Comprueba:** Escribe una nota de una línea basada en lo que ves: «Se añadió notas-version.md entre v0.1.0 y v0.1.1». Guarda la URL y comprueba que asignaste cada etiqueta al lado correcto.

[GitHub Docs: comparar commits y etiquetas](https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits)
