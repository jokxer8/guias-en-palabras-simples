# 11 · Comprueba versión y comandos disponibles

Un compañero recibe tu guion y aparece «comando no reconocido». Antes de instalar algo o cambiar el equipo, comparen qué consola y comandos tienen.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Cómo identificaste versión y edición? Diferencia entre cmdlet y salida. Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Get-Command busca existencia, no ejecuta el comando encontrado; ErrorAction SilentlyContinue omite aviso y no vuelve exitoso el hallazgo; Get-Help consulta ayuda disponible.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Escribe en la terminal PowerShell, no en un archivo de texto. `$` identifica una variable; `$PSVersionTable` es la tabla incluida por PowerShell que guarda datos de la sesión. El punto selecciona un dato de la tabla: `PSVersion` es la versión. `Get-Command` consulta qué comandos están disponibles. A continuación va el nombre buscado, sin ejecutarlo; `-ErrorAction` determina cómo tratar errores de esta consulta y `SilentlyContinue` evita mostrar el error de búsqueda en pantalla, sin instalar nada.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Anota la versión → Busca el comando → Interpreta la ficha](../assets/11-recorrido.svg)

</details>

## ¿Por qué?

Distinguir un comando ausente en la sesión de un problema al ejecutar el guion.

## ¿Para qué?

Para documentar, con una comprobación de solo lectura, el entorno donde quieres repetir un ejemplo.

## ¿Cómo?

Primero anota la versión. Después busca un comando que conoces y un nombre inventado. Predice cuál devolverá una ficha con información.

```powershell
$PSVersionTable.PSVersion
Get-Command Get-ChildItem -ErrorAction SilentlyContinue
Get-Command ComandoInventadoParaPracticar -ErrorAction SilentlyContinue
```

La ficha de `Get-ChildItem` indica que esa sesión lo encuentra; el nombre inventado no devuelve ficha. Si falta uno real, consulta su módulo, plataforma y versión admitida. Windows PowerShell 5.1 y PowerShell 7 son ediciones que pueden coexistir; una integración con correo, servicios remotos o un portal necesita requisitos y permisos propios y queda fuera de este ejercicio.

## ¿Cuándo usarlo?

Al compartir guiones entre equipos o al documentar si un ejemplo funciona en diferentes ediciones.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Busca Get-Date y un nombre ficticio imposible; registra existencia. | La ficha distingue comando reconocido de nombre inventado sin ejecutar los buscados. |
| Intermedio | Comprueba Get-ChildItem y Get-InformeInventado, versión y fuente; no ejecutes los comandos buscados. | Conserva versión, procedencia y disponibilidad para ambos nombres; no ejecuta los candidatos. |
| Difícil | Redacta matriz de compatibilidad para Get-Date, Get-Command y ficticio; registra versión, presencia y qué falta comprobar sin instalar nada. | La matriz identifica disponibilidad, entorno y comprobaciones pendientes sin instalar componentes. |

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tus resultados](../practicas/11-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Get-Command busca existencia, no ejecuta el comando encontrado. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Escribe una ficha para alguien que va a usar `Get-Date` y una herramienta hipotética de informes llamada `Get-InformeLocal`; comprueba ambos nombres sin ejecutarlos. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se verificaron los ejemplos en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command) · [Referencia complementaria](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 23, 49–52, 60, 70–72.

[← Anterior](10-previsualiza-cambios-y-cuida-credenciales.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Comprueba Get-Location y Get-FichasInexistente2027 sin ejecutarlos; registra presencia. Explica por qué encontrar un comando no certifica su ejecución.
- **7 días:** Identifica versión/edición y disponibilidad de Get-Location y Get-ListaInexistente2027 sin ejecutar; registra cuándo una función o cmdlet requiere entorno.
- **30 días:** Una revisión afirma que el comando funciona solo porque Get-Command encuentra nombre. Explica qué prueba segura y separada faltaría y conserva el comando inventado sin ejecución.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../evaluaciones/EVALUACIONES.md#recuperacion-2) desde esa fecha. No empiezan al leer una lección previa.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Antes de continuar: evaluación del módulo 2

Acabas de practicar Get-Command, versión y procedencia. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../evaluaciones/EVALUACIONES.md#modulo-2) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](11-comprueba-version-y-comandos-disponibles.md) y repite la [recuperación del módulo](../evaluaciones/EVALUACIONES.md#recuperacion-2).

**Siguiente:** [Siguiente · capítulo 12](12-practica-facil-inventaria-archivos.md) cuando hayas terminado las prácticas.
