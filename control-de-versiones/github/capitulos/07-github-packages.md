# 07 · GitHub Packages: encuentra una versión instalable

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-tu-primera-release.md) · [Siguiente →](08-github-actions.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras revisión y Release.

Paquete es artefacto distribuible, versión identifica edición, visibilidad indica quién accede; registro aloja paquete; no requiere instalar.

**Predice antes de comprobar:** Predice si un Release implica paquete instalable; consulta metadatos.

**Antes de empezar:** Lee primero qué diferencia una Release de una etiqueta; aquí solo vas a observar. Consulta: [06](06-tu-primera-release.md).

**Meta:** encontrar un paquete real y reconocer qué dato necesitarías para usarlo. **Tiempo estimado:** 8 minutos. Solo necesitas un navegador. No vas a instalar ni publicar nada.

![Mapa conceptual: Code guarda el código; Releases explica las versiones; Packages aloja artefactos instalables.](../../../assets/ruta-packages.svg)

El código fuente se lee o cambia; una Release anuncia una entrega; un paquete se prepara para una herramienta que lo instala o usa. El nombre identifica el paquete y la versión distingue sus entregas. El acceso de quien lo descubre no necesariamente prueba el acceso de otra persona.

## 1. Decide si necesitas Code, Releases o Packages

- **¿Por qué?** La misma aplicación puede aparecer en las tres secciones. Cada una resuelve una pregunta distinta.
- **¿Para qué?** Para ir directamente al código, a las novedades de una versión o al archivo preparado para instalar con una herramienta compatible.
- **¿Cómo?** Abre el [repositorio de Home Assistant](https://github.com/home-assistant/core). En **Code** puedes leer el código fuente; en [**Releases**](https://github.com/home-assistant/core/releases) puedes consultar versiones y sus notas; en [**Packages**](https://github.com/home-assistant/core/packages) puedes buscar la imagen de contenedor `home-assistant`.
- **¿Cuándo usarlo?** Si solo quieres compartir tu lista de estudio, basta el README; si quieres señalar una edición concreta de la lista, una Release. Un paquete tiene sentido si otra persona o sistema necesita instalar o reutilizar un artefacto.

![Maqueta de GitHub: la sección Packages de un repositorio permite abrir el paquete home-assistant; Releases lleva a las notas.](../../../assets/interfaz/07-1-encontrar-paquete.svg)

## 2. Lee el nombre, la versión y la visibilidad

- **¿Por qué?** El nombre del paquete se conserva mientras se publican versiones nuevas. Una etiqueta como `latest` puede acabar apuntando a otra versión.
- **¿Para qué?** Para registrar qué artefacto viste y comprobar si está disponible para quien lo necesita.
- **¿Cómo?** Abre la [ficha pública del paquete](https://github.com/home-assistant/core/pkgs/container/home-assistant). Ubica el nombre, la visibilidad y las instrucciones de instalación. Abre [**Versions**](https://github.com/home-assistant/core/pkgs/container/home-assistant/versions), elige una etiqueta publicada y copia en una nota su nombre, etiqueta y, si se muestra, el identificador que empieza por `sha256:` (digest). No ejecutes el comando. Si solo ves etiquetas de desarrollo, puedes anotarlas como ejemplo: no las confundas con una versión estable.
- **¿Cuándo usarlo?** Cuando debas documentar qué versión revisaste o preparar una instalación reproducible. Para compartir un paquete privado, revisa los permisos del registro: no todos heredan el acceso del repositorio de la misma manera.

![Maqueta de una ficha de contenedor: el nombre del paquete, Public y Versions se leen por separado. La etiqueta se consulta dentro de Versions.](../../../assets/interfaz/07-2-leer-version.svg)

**Ponlo a prueba:** Imagina dos lectores: uno quiere entender cómo se hizo un programa y otro ya sabe cómo instalarlo pero necesita una versión concreta. Elige para cada uno la pestaña que abrirías primero y justifícalo.

## Comprueba que lo entendiste

Completa esta ficha de lectura con lo que viste, sin crear nada en GitHub:

| Dato | Tu respuesta |
|---|---|
| ¿Dónde leerías qué cambió en una versión? | |
| ¿Qué paquete viste y en qué registro está? | |
| ¿Qué etiqueta elegiste y qué visibilidad muestra la ficha? | |

**Resultado esperado:** las novedades se consultan en **Releases**; el paquete es `home-assistant`, su registro es `ghcr.io` y su ficha es pública. La etiqueta que anotes puede cambiar según cuándo hagas el ejercicio. Si no encuentras **Packages** en otro repositorio, puede que no tenga paquetes asociados o que tu cuenta no tenga acceso.

[GitHub: ver paquetes](https://docs.github.com/en/packages/learn-github-packages/viewing-packages) · [GitHub: registro de contenedores](https://docs.github.com/en/packages/working-with-a-github-packages-registry/working-with-the-container-registry)

## Tres retos independientes

Fichas ficticias: Package libreta 1.0 y Release v1.0 notas; segunda ficha fichas 0.2, EquipoA, MIT. En la difícil el paquete esperado es EquipoA pero la ficha dice EquipoX y pide un token.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica nota de versión frente a paquete. **Aceptación:** Clasifica cada artefacto por función, identificando cuál describe una entrega y cuál está preparado para uso por una herramienta.

### Intermedia · transfiere

Localiza nombre, versión y licencia en ficha oficial o maqueta. **Aceptación:** Registra nombre, versión, licencia visible o no encontrada y procedencia, sin ejecutar ni instalar.

### Difícil · decide

Un paquete no coincide con propietario esperado y pide credenciales: decide. **Aceptación:** Describe cómo comprobar propietario, fuente y permisos, sin facilitar credenciales ni adoptar el paquete sin revisión.

**Diagnóstico:** Si nombre similar pertenece a otro autor, verifica propietario y origen antes de instalar.

[Pistas graduales](../practicas/07-pistas-3-0.md) · [Rectifica tu solución](../practicas/07-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Clasifica ficha Package notas v1 y Release v1 con notas; explica cuál distribuye artefacto y cuál describe entrega.
- 7 días: Maqueta paquete fichas v0.2, propietario EquipoA, licencia MIT; verifica campos frente a ficha v0.1.
- 30 días: Un paquete parece igual pero pertenece a EquipoX y exige token en comentario. Decide qué revisar sin instalar ni compartir.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 08](08-github-actions.md).
