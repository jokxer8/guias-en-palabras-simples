# 01 · Crea tu repositorio con un README

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-primer-issue.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras archivos, carpetas y propósito.

Repositorio privado limita acceso; README.md es un archivo Markdown; # y ## son niveles de título; Commit changes registra la edición.

**Predice antes de comprobar:** Predice cómo se verá # antes de abrir Preview y cambia título.

**Antes de empezar:** Navegador y cuenta para la práctica. Si solo quieres leer, no abras una cuenta todavía.

**Meta:** crear `mi-primer-proyecto` en GitHub y dejar una presentación que se lea al entrar. **Tiempo estimado:** 5–8 minutos.

## En palabras simples

Las imágenes de los pasos son **maquetas de la interfaz**, con datos de práctica. [Consulta la pantalla o el paso oficial: crea tu repositorio](https://docs.github.com/en/get-started/start-your-journey/creating-a-repository-for-your-project-on-github).

**Git** registra versiones de archivos. **GitHub** es el sitio donde puedes guardar esos proyectos y trabajar con otras personas. En este capítulo todo se hace en el navegador.

Un **repositorio** es el espacio de tu proyecto: guarda archivos y su historial. El **README** es la hoja de bienvenida. Dice qué es el proyecto y por dónde empezar. Un **commit** registra un cambio con una nota que explica qué hiciste. Aquí guardarás uno con el botón **Commit changes**; en el capítulo 03 aprenderás a encontrarlo en el historial.

![Maqueta del repositorio privado con README.md en la lista de archivos y su texto debajo.](../../../assets/ejemplo-repositorio.svg)

El README explica el proyecto; Markdown es la forma de escribir ese texto con marcas sencillas. En el ejemplo, `#` anuncia el título y `##` abre una sección. **Preview** muestra cómo quedará antes de guardarlo.

### Cómo llegar a otro archivo o a una sección

Piensa en un cartel que dice «Lee el manual». El cartel es el texto que ves; la dirección indica adónde ir. Markdown separa ambos: los corchetes `[ ]` contienen el texto que leerás; los paréntesis `( )` contienen el destino.

```markdown
[Lee el manual](docs/manual.md)
[Ve a los materiales](#materiales)
```

- En la primera línea, `docs/manual.md` es una **ruta relativa**: desde la carpeta del README, entra en `docs` y busca `manual.md`. El enlace solo funciona si ese archivo existe en la revisión que estás leyendo.
- En la segunda línea, `#materiales` es un **ancla**: indica una sección del archivo actual. A diferencia del `#` al comienzo de un título, aquí se escribe dentro de la dirección. Imagina que el README tiene este encabezado:

```markdown
## Materiales
```

GitHub genera un identificador de sección a partir del encabezado. Para un título sencillo utiliza minúsculas y cambia cada espacio por un guion: `## Materiales de estudio` se convierte en `#materiales-de-estudio`.

Predice adónde irán los dos enlaces. Luego prueba estos dos enlaces reales de la guía: [abrir el índice de capítulos](README.md) y [saltar a Escribir el README](#2-escribir-el-readme). Uno abre otro archivo; el otro te deja en este y desplaza la vista a su encabezado. Comprueba que el texto que aparece es el esperado, no solo que se abrió una página.

Para obtener el identificador real en GitHub, abre el archivo guardado en su vista de lectura, coloca el puntero junto al encabezado y pulsa el icono de enlace que aparece; copia el fragmento a partir de `#` desde la dirección del navegador. Si el icono no aparece, usa el menú del esquema del documento para localizar la sección. Algunos encabezados con signos, formato o nombres repetidos llevan identificadores distintos de la regla sencilla; copia el enlace real en vez de adivinarlo. Sin cuenta puedes usar la maqueta: el ejemplo de las dos líneas es conceptual y no exige crear todavía el archivo del manual. [Documentación oficial sobre enlaces y secciones](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax#section-links).

## 1. Crear un repositorio

- **¿Por qué?** Si el trabajo queda repartido entre carpetas y correos, cuesta saber cuál es la versión actual.
- **¿Para qué?** Para reunir los archivos de un proyecto y ver su historial en un solo lugar.
- **¿Cómo?** Con sesión iniciada en GitHub, abre **+ → New repository** en la barra superior, nómbralo `mi-primer-proyecto`, confirma que tu cuenta sea la propietaria, elige **Private**, activa **Add README** y pulsa **Create repository**.
- **¿Cuándo usarlo?** Al iniciar un trabajo que quieras ordenar y guardar por versiones, aunque todavía no tenga código.

![Maqueta: GitHub › New repository. Ajusta la visibilidad antes de crear. La portada muestra Private y README.md.](../../../assets/interfaz/01-1-nuevo-repositorio.svg)

## 2. Escribir el README

- **¿Por qué?** Quien entra al proyecto por primera vez no conoce tus archivos ni sabe por dónde empezar.
- **¿Para qué?** Para explicar qué es el proyecto y qué se puede encontrar o hacer en él.
- **¿Cómo?** Abre `README.md`, pulsa el lápiz **Edit this file**, redacta una presentación con el ejemplo de abajo como modelo y guarda con **Commit changes**. Usa un mensaje claro como `Explicar el propósito del proyecto`. En tu repositorio privado de práctica puedes guardar en la rama actual si GitHub lo permite.
- **¿Cuándo usarlo?** Escríbelo al crear el proyecto y actualízalo si cambian los pasos de uso o el contenido que ofreces.

![Maqueta: Code › README.md › Editor. Usa el lápiz para abrir el editor. Vuelve a la portada y revisa el título.](../../../assets/interfaz/01-2-editar-readme.svg)

```markdown
# Mi primer proyecto

Aquí practico GitHub con archivos de ejemplo.

[Ir a los materiales](#materiales)

## Materiales

Notas y ejercicios que puedo compartir sin usar datos reales.
```

**Ponlo a prueba:** En vez de copiar la presentación, ponle tu propio título a un proyecto ficticio y escribe una línea que diga para qué sirve. Antes de previsualizar, predice qué parte se verá como título principal y adónde llegará el enlace de materiales. Cuando guardes la edición, prueba el enlace desde la vista de lectura. Si cambias el título «Materiales» por «Recursos», cambia también el fragmento del enlace y vuelve a probarlo: guardar el archivo sin comprobarlo puede dejar un enlace que abre la página, pero no salta a la sección.

## Comprueba que funcionó

En la pestaña **Code**, debes ver `README.md` en la lista y el título que escribiste debajo. Si todavía dice el nombre antiguo, revisa si guardaste el cambio en la rama que estás viendo.

**Antes de compartir:** guardar un archivo no cambia la visibilidad del repositorio. Si quieres hacerlo público más adelante, revisa los archivos y su historial; no subas secretos, datos privados ni material ajeno sin permiso.

[GitHub: crear un repositorio](https://docs.github.com/es/repositories/creating-and-managing-repositories/creating-a-new-repository) · [GitHub: editar un archivo](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)

## Tres retos independientes

El catálogo ficticio es de libros. Para el reto difícil, los nombres main y ensayo identifican dos líneas de historial (ramas): en main el README dice «Catálogo»; en ensayo, «Catálogo 2». El repositorio es privado. Aquí basta leer esas referencias; crear ramas se enseña en 04.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Presenta un catálogo ficticio en README con título y sección que expliques con tus propias palabras. Añade un enlace que salte a esa sección dentro del mismo archivo. **Aceptación:** La portada tiene un título principal y una sección subordinada con propósito explícito; la vista previa distingue su jerarquía y el enlace coincide con el encabezado elegido.

### Intermedia · transfiere

Crea repositorio privado propio y una portada con cómo iniciar, solo datos ficticios. **Aceptación:** Identifica el proyecto privado, su README, el apartado que explica cómo iniciar y el registro del cambio con mensaje propio.

### Difícil · decide

Una portada cambió en otra rama; identifica revisión y privacidad antes de compartir. **Aceptación:** Identifica la referencia donde quedó la edición y documenta qué revisión y visibilidad deben comprobarse antes de compartir.

**Diagnóstico:** Si portada no cambia, revisa rama, archivo y si guardaste.

[Pistas graduales](../practicas/01-pistas-3-0.md) · [Rectifica tu solución](../practicas/01-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Redacta en papel una portada de un catálogo de plantas con # título y ## sección de uso. Elige el texto del enlace y el identificador que llevaría a esa sección.
- 7 días: Proyecto ficticio inventario con README guardado en main; propone título y explica cómo verificar que quedó registrado.
- 30 días: Maqueta: README en main dice «Catálogo», en ensayo «Catálogo 2» y repo privado. Indica qué versión se leerá al abrir main y qué comprobar al compartir.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 01–04](../EVALUACION-ACUMULATIVA.md#tramo-01-04). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 02](02-primer-issue.md).
