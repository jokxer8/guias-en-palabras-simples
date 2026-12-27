# 05 · Filtra objetos y exporta un CSV

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](04-forma-registros-con-cadenas-y-objetos.md) · [Siguiente tema](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué significa pipeline? Qué diferencia hay entre objetos y texto? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Where-Object ejecuta el bloque de filtro; $_ representa objeto actual, -le incluye límite; Export-Csv produce archivo y Import-Csv lo reconstruye con propiedades de texto.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

La coordinación solo necesita un archivo con materiales por reponer. Primero decidirás qué filas entran y qué columnas verá la persona que lo recibe. `|` pasa el resultado; `Where-Object` filtra, `$_` es el objeto actual, `-lt 5` significa menos de cinco, `Select-Object` elige columnas, `Export-Csv` guarda la tabla e `Import-Csv` vuelve a leerla.

## ¿Por qué?

Si guardas la salida de una tabla visual, es difícil volver a usar sus datos para otro informe.

## ¿Para qué?

Pasar registros por una canalización, conservar solo los que cumplen una condición y guardar las columnas elegidas en un CSV de práctica.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Recibe los objetos → Filtra y selecciona → Exporta y vuelve a leer](../assets/05-recorrido.svg)

</details>

No pongas `Format-Table` antes de exportar: convertiría los registros en instrucciones de presentación. El ejemplo crea una subcarpeta única en el directorio temporal y no modifica archivos existentes. PowerShell mueve principalmente objetos entre cmdlets; una aplicación externa puede recibir o devolver texto, como ocurre normalmente en una canalización de Bash.

**Antes de probarlo:** Haz el filtro a mano: Papel tiene 3 y pasa; Tijeras tiene 5 y no pasa; Lápices tiene 8 y no pasa. La primera parte prepara una carpeta temporal; la última comprueba el contenido guardado, no solo lo que se vio en pantalla.

```powershell
$carpeta = Join-Path ([IO.Path]::GetTempPath()) ("guia-ps-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $carpeta | Out-Null
$csv = Join-Path $carpeta 'materiales-bajos.csv'
$items = @(
    [pscustomobject]@{ Nombre = 'Papel'; Cantidad = 3 }
    [pscustomobject]@{ Nombre = 'Tijeras'; Cantidad = 5 }
    [pscustomobject]@{ Nombre = 'Lápices'; Cantidad = 8 }
)
$items |
    Where-Object { $_.Cantidad -lt 5 } |
    Select-Object Nombre, Cantidad |
    Export-Csv -LiteralPath $csv -NoTypeInformation -Encoding utf8
$releidos = @(Import-Csv -LiteralPath $csv)
"Archivo de práctica: $csv"
"Filas: $($releidos.Count)"
"Resultado: $($releidos[0].Nombre) / $($releidos[0].Cantidad)"
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** El CSV tiene los encabezados `Nombre` y `Cantidad` y un solo registro: Papel, 3. La consola muestra `Filas: 1` y `Resultado: Papel / 3`. Tras `Import-Csv`, los valores vuelven como texto: usa `[int]` al compararlos como cantidades. En una comparación textual, "12" precede a "3" por su primer carácter; como números, 12 supera 3. Con `([int]$_.Cantidad) -le 3` la izquierda se convierte en entero antes de comparar. Comprueba primero el tipo con GetType().Name (capítulo 02). Un archivo CSV completo que incluya 12 permite detectar el error; si filtras antes de exportar, no podrás verificar esa diferencia después.

</details>

## ¿Cuándo usarlo?

Para compartir resultados tabulares o conservar una salida sin guardar datos innecesarios. Si tu otra herramienta espera punto y coma, configura el mismo delimitador al importar y exportar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Filtra fichas X=2,Y=6,Z=4 con tope 4; muestra nombres. | Muestra únicamente nombres cuya cantidad no supera el tope. |
| Intermedio | Exporta a carpeta nueva los registros A=1,B=5,C=6 con máximo 5, relee CSV y cuenta. | El CSV tiene encabezados y filas correctos, se guarda fuera del origen y se reimporta para contar. |
| Difícil | Con fichas 0,5,6,10 compara dos CSV nuevos (tope 5 y 10), conserva nombres/cantidad y contrasta número tras conversión a entero. | Los dos CSV conservan nombre/cantidad, aplican límites distintos y se comparan usando cantidades enteras. |

[Pistas progresivas](../practicas/05-pistas.md) · [Rectifica tus resultados](../practicas/05-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Where-Object ejecuta el bloque de filtro. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Conserva cantidades de hasta 5 inclusive y verifica el archivo reimportado. Muestra los nombres de todas las coincidencias.

Para incluir el límite, escribe de memoria qué nombres deberían quedar y verifica el CSV reimportado. Explica por qué cambia el número de filas pero no el nombre de las columnas.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se encontró `pwsh` en el entorno de revisión.

[Canalizaciones](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pipelines) · [Export-Csv](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/export-csv) · [Import-Csv](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/import-csv) · [GoalKicker: 25, 28–29 y 32–34](https://goalkicker.com/PowerShellBook/)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En A=3,B=4,C=1, exporta mentalmente nombres al tope 3; cuántas filas tendrá la tabla? Explica por qué las cantidades CSV reimportadas requieren conversión.
- **7 días:** En objetos A=1,B=3,C=12 exporta CSV de hasta 3 en destino nuevo, reimporta y comprueba nombres, filas y tipos esperados; compara números solo tras convertir.
- **30 días:** CSV importado tiene Cantidad "12" y "3"; una comparación textual puede aceptar 12 bajo un máximo 3. Explica conversión y prueba inclusiva sin modificar datos fuente.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-05).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../evaluaciones/EVALUACIONES.md#recuperacion-1) desde esa fecha. No empiezan al leer una lección previa.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

[Siguiente](06-reutiliza-un-calculo-con-un-modulo.md).

## Antes de continuar: evaluación del módulo 1

Acabas de practicar Where-Object, Export-Csv e Import-Csv. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../evaluaciones/EVALUACIONES.md#modulo-1) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](05-filtra-objetos-y-exporta-csv.md) y repite la [recuperación del módulo](../evaluaciones/EVALUACIONES.md#recuperacion-1).

**Siguiente:** [Siguiente · capítulo 06](06-reutiliza-un-calculo-con-un-modulo.md) cuando hayas terminado las prácticas.
