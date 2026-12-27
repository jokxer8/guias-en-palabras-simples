# Evaluación acumulativa por módulos · 3.1

[Guía](README.md) · [Plan Maestro](PLAN-MAESTRO.md)

Realiza cada caso al terminar su tramo, con datos ficticios. Entrega predicción, procedimiento, evidencia, decisión y ayuda recibida. Trabaja en papel o una copia desechable. No consultes la rectificación antes del intento; no se afirma que estas pruebas se hayan ejecutado.

## Tramo 01–04

<a id="tramo-01-04"></a>

[Volver al capítulo 04](capitulos/04-ramas-y-pull-requests.md) · [Refuerzo 01](capitulos/01-repositorio-y-readme.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 05](capitulos/05-github-projects.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-01-04)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Maqueta privada biblioteca en la revisión A (main). Los dos archivos existen, con el siguiente contenido mínimo. No necesitas crearlos en GitHub para resolver el caso:

```markdown
# Biblioteca de práctica

[Consultar el horario](docs/manual.md#horarios)
```

El archivo `docs/manual.md` contiene:

```markdown
# Manual

## Horario

Lunes a viernes.

## Préstamos

Consulta las fichas.
```

Redacta el issue reproducible con ruta, referencia y resultado observado/esperado; determina cómo corregir solo el enlace y representa un PR desde la rama de trabajo reparar-armonía a base main. **Prueba discriminante:** el archivo existe antes y después; una revisión que solo comprueba si abre el documento no basta. Debes determinar si llega al encabezado «Horario» y no a «Préstamos» ni a cualquier otro. No simules publicación ni aprobación. Anota la comprobación en maqueta y, opcionalmente, en un repositorio privado propio.

**Segundo intento independiente:** si el manual cambia posteriormente «Horario» por «Horario de biblioteca», y en esa misma revisión el texto bajo el nuevo título no cambia, ajusta tu estrategia y explica qué debe comprobarse en la ruta y el fragmento. No hace falta abrir un issue real.

**Criterio:** Entrega README, issue reproducible y una propuesta con cambio único, base/origen y criterio de aceptación; no publiques un ejercicio ficticio.



## Tramo 05–06

<a id="tramo-05-06"></a>

[Volver al capítulo 06](capitulos/06-tu-primera-release.md) · [Refuerzo 05](capitulos/05-github-projects.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 07](capitulos/07-github-packages.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-05-06)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

En papel, ficha 11 corregir enlace (prueba mostrada en revisión A) y 12 agregar búsqueda (no iniciada). Hito v0.2 contempla las dos, pero el borrador debe describir solo enlace y limitación. Etiqueta propuesta debe apuntar a A, que contiene arreglo; revisión previa Z no lo contiene.

**Criterio:** Presenta dos fichas, una pendiente y borrador de v0.2 que indica revisión exacta y alcance, sin afirmar entrega completada.



## Tramo 07–10

<a id="tramo-07-10"></a>

[Volver al capítulo 10](capitulos/10-respuestas-en-discussions.md) · [Refuerzo 07](capitulos/07-github-packages.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 11](capitulos/11-reportar-un-enlace-roto.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-07-10)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Maqueta Package notas 0.2, propietario EquipoA; Release v0.2, etiqueta v0.2→B con manual incluido. Run 4: checkout Failure «permiso denegado», test Skipped. Run 5: checkout Success, test Success, resumen escrito. Discussion: respuesta aceptada para 0.1 usa interfaz anterior; todavía no sabes si es aplicable a 0.2.

**Criterio:** Identifica paquete, Release, etiqueta y versión; muestra por qué checkout fallido impide atribuir un resultado y limita la respuesta aceptada a su contexto.



## Tramo 11–16

<a id="tramo-11-16"></a>

[Volver al capítulo 16](capitulos/16-plantilla-para-reportar-errores.md) · [Refuerzo 11](capitulos/11-reportar-un-enlace-roto.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 17](capitulos/17-resuelve-un-conflicto.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-11-16)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Catálogo ficticio: revisión A README→docs/guia.md#antigua, sección presente Uso (#uso). B corrige enlace y agrega línea «Fecha 99» no solicitada; requisito fecha 12. Diseña reporte, propuesta de corrección puntual y permalink ficticio de cada revisión; compara diff, plantea cómo retirar solo Fecha 99 sin perder ancla y crea plantilla de reportes con pasos, revisión y observado/esperado.

**Criterio:** Entrega reporte, cambio acotado, enlace permanente, comparación y plan de reversión que conserva historial, más una plantilla con datos necesarios.



## Tramo 17–18

<a id="tramo-17-18"></a>

[Volver al capítulo 18](capitulos/18-comprueba-antes-de-fusionar.md) · [Refuerzo 17](capitulos/17-resuelve-un-conflicto.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 19](capitulos/19-prepara-instrucciones-para-colaborar.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-17-18)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Propuesta con conflicto: rama actual «Sala 1», propuesta «Sala 2», no hay acuerdo. Check de Markdown Success; ninguna prueba de acuerdo sobre sala. Regla exige una revisión y todavía no existe. Decide integración y enuncia datos mínimos para permitirla después. Compara también con un segundo caso en que hay acuerdo escrito Sala 2, revisión válida y prueba de contenido.

**Criterio:** Justifica la decisión sin cambiar protecciones; señala qué demuestra el check y qué acuerdo falta para resolver el conflicto.



## Tramo 19–20

<a id="tramo-19-20"></a>

[Volver al capítulo 20](capitulos/20-integra-y-demuestra-tu-entrega.md) · [Refuerzo 19](capitulos/19-prepara-instrucciones-para-colaborar.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 21](capitulos/21-agrupa-trabajo-para-una-entrega-con-hitos.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-19-20)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Manual: issue 21 reporta enlace raíz mapa.md ausente; PR 22 propone docs/mapa.md; revisión B contiene destino y en maqueta abre encabezado Mapa. Revisión A no tiene arreglo. Describe reglas para contribuir sin datos privados, conexión issue/PR/diff/prueba y permalink de B. Supón que Release v1 etiqueta A; determina si entrega incluye corrección.

**Criterio:** Explica requisitos y límites para colaborar; traza la misma mejora desde su ficha al cambio, prueba y enlace exactos.



## Tramo 21–26

<a id="tramo-21-26"></a>

[Volver al capítulo 26](capitulos/26-manten-una-entrega-despues-de-publicarla.md) · [Refuerzo 21](capitulos/21-agrupa-trabajo-para-una-entrega-con-hitos.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuar al capítulo 27](capitulos/27-practicas-faciles-sigue-el-rastro-de-un-cambio.md) · [Rectifica este tramo después del intento](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md#tramo-21-26)

Intenta sin solución; si necesitas pistas o rectificación, registra la ayuda y vuelve a intentarlo con datos diferentes.

Calendario ficticio: issue40 «agenda.md vacío» en A. Hito 0.3 contiene este arreglo y otro pendiente (probar móvil). PR41 propone rellenar agenda.md con «Lunes 9» en B. Revisor comenta línea 2 que aún dice «Lunes 8» en C; se corrige en D según requisito 9. Run A checkout Success/test -s Failure código 1, archivo 0 bytes; run D checkout Success/test -s Success, revisión textual muestra Lunes 9. Etiqueta v0.2→A. Prepara plantilla, comentario, informe y notas borrador v0.3 que no afirmen publicación.

**Criterio:** Relaciona hito, propuesta, comentario de línea, log y notas de versión; distingue etiqueta anterior y commit corregido sin afirmar pruebas ajenas.

[Rectifica las evaluaciones](practicas/RECTIFICA-EVALUACIONES-ACUMULATIVAS.md), cuando hayas terminado. [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

**Evaluación de 100 puntos:** aplica la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md), umbral orientativo 80 y requisitos esenciales. Distingue autonomía 0–4 del puntaje. No marques competencia sin evidencia propia; el incumplimiento de un requisito esencial impide aprobar aunque los otros puntos sumen 80.
