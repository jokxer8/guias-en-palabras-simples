# Rectificación de evaluaciones acumulativas

[Volver a la evaluación](../EVALUACION-ACUMULATIVA.md). No hay certificación técnica ni pedagógica nueva.

## Tramo 01–03

<a id="tramo-01-03"></a>

[Volver al encargo](../EVALUACION-ACUMULATIVA.md#tramo-01-03) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo 01](../capitulos/01-primer-historial-local.md) · [Continuar al capítulo siguiente](../capitulos/04-crea-una-rama-local.md)

<details>
<summary>Rectificación razonada y variante de refuerzo</summary>

Antes de add, diff normal +B, staged vacío. Después de preparar B y agregar C, staged +B, normal +C. Commit nuevo contiene A y B, trabajo A B C, salida/informe.txt sigue en disco ignorado. Un segundo add metería C sin permiso; eliminar informe incumple conservación, y commit con selección vacía no guarda B. Refuerzo 01–03. Nuevo ensayo: registra X, prepara Y, edita Z, ignora /temp/.

</details>

## Tramo 04–06

<a id="tramo-04-06"></a>

[Volver al encargo](../EVALUACION-ACUMULATIVA.md#tramo-04-06) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo 04](../capitulos/04-crea-una-rama-local.md) · [Continuar al capítulo siguiente](../capitulos/07-conecta-tu-repositorio-con-un-remoto-privado.md)

<details>
<summary>Rectificación razonada y variante de refuerzo</summary>

Base A recibe B → portada Horario/Lunes; C queda únicamente en ensayo-domingo, no fue integrado. D añade Domingo inválido porque solo se permiten lunes a viernes. Identifica hash de D en log y comprueba su diff. Revert D crea E; base contiene Horario/Lunes, historia A,B,D,E conserva error y remedio, C sigue independiente. Si reviertes B se pierde Lunes; si integras C también, aparece un segundo origen de Domingo; si borras D del historial falla requisito. Verifica contenido e historia por rama. Refuerzo 04–06; réplica con Martes aprobado, Sábado rechazado.

</details>

## Tramo 07–10

<a id="tramo-07-10"></a>

[Volver al encargo](../EVALUACION-ACUMULATIVA.md#tramo-07-10) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo 07](../capitulos/07-conecta-tu-repositorio-con-un-remoto-privado.md) · [Continuar al capítulo siguiente](../capitulos/11-practicas-faciles-reconoce-que-guardo-git.md)

<details>
<summary>Rectificación razonada y variante de refuerzo</summary>

Antes de fetch, copia local tiene B, referencia remota anterior A; después origin/main→C y rama/archivo local mantienen B. Ramas divergentes no permiten ff-only; combina el acuerdo en revisión D, verificando «Sala 2, Hora 15» sin marcadores. Etiqueta v0.2→D; si remoto recibe rama pero no etiqueta, distingue ambos; hashes reales solo de ejecución. Una solución que elige rama entera pierde sala u hora; un fetch no integra; etiqueta antigua no prueba D. Refuerzo 07–10; réplica Sala 3/Hora 16.

</details>
