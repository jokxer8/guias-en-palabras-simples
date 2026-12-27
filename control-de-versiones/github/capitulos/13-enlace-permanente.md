# 13 · Comparte un enlace que no cambie

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](12-revisar-un-cambio-pequeno.md) · [Siguiente →](14-revertir-un-cambio.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras commit y referencia.

Permalink fija identificador de commit; URL de rama cambia con nuevos registros; enlace no modifica permisos.

**Predice antes de comprobar:** Predice qué enlace conserva texto después de editar rama.

**Antes de empezar:** Reconoce un commit y la rama predeterminada. La práctica de lectura usa la guía pública. Consulta: [03](03-primer-commit.md), [12](12-revisar-un-cambio-pequeno.md).

**Meta:** Compartir una revisión concreta de un archivo desde el navegador. No necesitas permisos de edición. **Tiempo estimado:** 8 minutos.

El nombre `main` señala lo que haya ahora en una rama; un identificador de commit señala un registro concreto. Pueden abrir el mismo archivo hoy y mostrar contenidos diferentes después de otra edición. `y` permite pasar del enlace de la rama a la referencia fija.

## 1. Distingue el enlace de una rama del enlace de un commit

**¿Por qué?** La rama predeterminada avanza con el proyecto. Si citas un archivo de esa rama, el lector puede ver algo distinto más adelante.

**¿Para qué?** Para señalar exactamente qué documento revisaste o entregaste.

**¿Cómo?** Abre el [capítulo 12 en la rama main](12-revisar-un-cambio-pequeno.md) y el [mismo capítulo en su revisión de publicación](https://github.com/jokxer8/guias-en-palabras-simples/blob/3eaaab8eaa99efeb98aa59f85d56524cca18da30/github/capitulos/12-revisar-un-cambio-pequeno.md). Compara el segmento que aparece justo después de `/blob/`: en un enlace dice `main`; en el otro hay un identificador de commit. Pueden mostrar el mismo contenido si ese archivo no cambió: la diferencia está en cuál revisión señala cada dirección.

**¿Cuándo usarlo?** Usa la rama para enviar la guía vigente; usa el commit para respaldar una revisión, una entrega o un informe.

![Maqueta: Guía vigente; …/blob/main/…; Sigue la rama; Revisión fija; …/blob/3eaaab8…/github/…; Apunta a un commit.](../../../assets/interfaz/13-1-enlace-permanente.svg)

## 2. Copia y verifica tu propio enlace fijo

**¿Por qué?** Copiar la dirección que ya ves no la convierte en permanente.

**¿Para qué?** Para que otras personas puedan abrir la misma revisión del archivo, si tienen acceso.

**¿Cómo?** En la página del archivo en GitHub, pulsa `y` sin tener el cursor en un campo de texto. Copia la URL completa y ábrela en otra pestaña. Si el atajo está desactivado, abre el historial del archivo, elige el commit pertinente y navega al archivo en esa revisión. Verifica que la dirección use el identificador del commit y no la rama. El enlace no concede acceso a repositorios privados.

**¿Cuándo usarlo?** Antes de enviar evidencia cuyo contenido no debe cambiar; conserva además el enlace vigente si la otra persona necesita seguir futuras ediciones.

![Maqueta: Página del archivo; Tecla y; No uses el cuadro de búsqueda; Barra de direcciones; /blob/ + commit; Copia la URL completa.](../../../assets/interfaz/13-2-enlace-permanente.svg)

**Ponlo a prueba:** Si tienes que citar las instrucciones que otra persona revisó hoy, decide qué URL compartirías y cómo explicarías el motivo sin usar el atajo como justificación.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** Entrega dos enlaces para el mismo archivo y explica cuál usarías para una entrega y cuál para consultar la versión vigente.

</details>

[GitHub Docs: enlaces permanentes](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)

## Tres retos independientes

Direcciones ficticias: /blob/main/README.md y /blob/abc123/README.md; revisión A contiene «Sala 1», B contiene «Sala 2». Los rótulos breves A y B solo representan identificadores en papel. Para el informe antiguo main cambió a B y el problema pertenecía a A.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Distingue dos URLs ficticias con rama main y hash. **Aceptación:** Señala qué parte variable o fija identifica la revisión de cada dirección y qué evidencia conserva.

### Intermedia · transfiere

Guarda ruta con revisión inicial y otra posterior; identifica cuál prueba cambio. **Aceptación:** Documenta los dos enlaces y sus contenidos, indicando cuál se asocia con cada revisión.

### Difícil · decide

Informe de error referencia main que ya cambió; reconstruye evidencia sin exponer datos. **Aceptación:** Sustituye la referencia mutable por una referencia comprobable y explica qué acceso se necesita preservarse.

**Diagnóstico:** Si link permanente falla para otro lector, verifica permisos.

[Pistas graduales](../practicas/13-pistas-3-0.md) · [Rectifica tu solución](../practicas/13-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Compara /blob/main/README.md y /blob/abc123/README.md en URLs ficticias.
- 7 días: Revisión A lee «Sala 1», B «Sala 2»; selecciona enlaces fijos para demostrar antes/después.
- 30 días: Informe antiguo enlaza main y ya muestra arreglo. Explica cómo reconstruir versión defectuosa con autorización.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 14](14-revertir-un-cambio.md).
