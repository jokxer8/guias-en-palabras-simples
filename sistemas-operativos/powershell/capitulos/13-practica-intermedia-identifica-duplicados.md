# 13 · Práctica intermedia: identifica duplicados sin borrar

Dos archivos pueden llamarse igual y contener datos diferentes; también pueden tener nombres distintos y contenido idéntico. En esta práctica aprenderás a preparar una lista de candidatos a duplicados por contenido sin tocar los originales.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué diferencia hay entre tamaño y contenido? Qué hace una agrupación? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Get-FileHash calcula una huella; Group-Object agrupa propiedades; candidatos a duplicado no son autorización de borrado. La igualdad de hash orienta, no distingue roles de archivo.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Crea una carpeta de práctica y una subcarpeta `muestras`. Guarda `nota.txt` con un texto breve, duplica manualmente ese archivo como `copia.txt` manteniendo exactamente los bytes y crea `otra.txt` con contenido distinto. `Get-FileHash` calcula una huella del contenido; `-Algorithm SHA256` selecciona el algoritmo; `-LiteralPath` recibe el nombre completo exacto. `ForEach-Object` procesa un objeto a la vez: las llaves encierran el bloque de pasos y `$_` es el elemento actual. `.FullName` recupera su ruta. `Group-Object Hash` junta objetos por la propiedad de huella; `Where-Object` conserva los grupos que cumplen la condición. `.Count` indica cuántos elementos tiene cada grupo y `-gt` significa «mayor que». La variable `$grupos` conserva los grupos. `foreach` recorre una colección; `in` indica de dónde toma cada grupo. `.Group` contiene los objetos originales de ese grupo. No uses comandos de borrado ni escritura sobre muestras. Los paréntesis de `foreach` rodean su condición de recorrido; el bloque posterior lleva llaves. `$grupo` es una variable temporal para un grupo. La barra vertical al final de una línea continúa la cadena de comandos en la línea siguiente.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Lee los archivos → Agrupa por huella → Revisa sin borrar](../assets/13-recorrido.svg)

</details>

## ¿Por qué?

El nombre y el tamaño por sí solos no identifican contenido igual.

## ¿Para qué?

Encontrar grupos candidatos a duplicación y producir un informe de revisión manual.

## ¿Cómo?

Predice si nota.txt y copia.txt quedarán juntas. Desde la carpeta padre de práctica:

```powershell
$grupos = Get-ChildItem -LiteralPath ./muestras -File |
    ForEach-Object { Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256 } |
    Group-Object Hash |
    Where-Object { $_.Count -gt 1 }

foreach ($grupo in $grupos) {
    $grupo.Group | Select-Object Hash,Path
}
```

La primera etapa enumera archivos; después se calcula una huella por ruta. La agrupación busca huellas iguales y el filtro conserva grupos con más de un archivo. El recorrido final muestra rutas y huellas sin modificar archivos. Deberían aparecer nota y copia, no otra. El orden de salida puede variar. Si una ruta falla en la lectura, revisa el error y no interpretes la ausencia como ausencia de duplicado. Igualdad de SHA-256 es un buen criterio de candidatos, no una autorización de borrado: pueden existir copias necesarias; para una decisión definitiva comprueba acceso, propósito y contenido.

## ¿Cuándo usarlo?

Al preparar una auditoría de almacenamiento. No ejecutes un borrado automático a partir de este listado.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Dos copias binarias iguales y otro archivo: registra sus huellas. | Identifica candidatos por huella, no por nombre; conserva los tres archivos. |
| Intermedio | Tres iguales y dos distintos; agrupa solo grupos con más de uno y conserva los cinco. | Agrupa solo huellas con más de un miembro y confirma total original de archivos. |
| Difícil | Repite con un byte cambiado en una copia, distingue grupos antes/después y confirma número de archivos inalterado. | Un cambio de contenido modifica solo el grupo que corresponde; ningún archivo se borra. |

[Pistas progresivas](../practicas/13-pistas.md) · [Rectifica tus resultados](../practicas/13-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Get-FileHash calcula una huella. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Prepara otros cuatro nombres: `original.txt`, `respaldo.txt` y `copia2.txt` como copias binarias iguales, y `distinto.txt` de otro contenido. Comprueba que obtienes tres candidatos en un grupo y ninguno para el distinto. Modifica solo `copia2.txt` de práctica y repite: deben quedar dos candidatos y cuatro archivos. Anota resultados antes y después.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se ejecutaron estas instrucciones en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash) · [Export-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/export-csv) · [Group-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/group-object) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/).

[← Anterior](12-practica-facil-inventaria-archivos.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Tres archivos con AA, AA y AB. Predice grupos antes y tras cambiar una copia a AC sin borrar.
- **7 días:** resuelve la recuperación de [módulo 3](../evaluaciones/EVALUACIONES.md#recuperacion-3), indicando qué parte aplica a Huella SHA256 y grupos.
- **30 días:** completa la transferencia de [módulo 3](../evaluaciones/EVALUACIONES.md#recuperacion-3); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

Para la evaluación acumulativa, entrega además una tabla de casos nuevos de los capítulos que acabas de combinar, y una explicación de los límites del proyecto. No uses el ejemplo resuelto como prueba de autonomía.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 14](14-practica-avanzada-comando-de-revision-auditable.md) cuando hayas terminado las prácticas.
