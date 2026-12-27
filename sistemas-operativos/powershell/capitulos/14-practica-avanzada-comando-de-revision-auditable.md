# 14 · Práctica avanzada: comando de revisión con WhatIf, Pester y salida auditable

Imagina que una oficina necesita generar un inventario de una carpeta todos los días. La dificultad no es solo enumerar archivos: hace falta saber si se escribió el informe, comprobar que el modo de simulación no escribe nada y guardar evidencia de los casos de prueba. Solo usarás archivos inventados en un directorio desechable.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Recuerda WhatIf, CSV y detección de errores. Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** CmdletBinding(SupportsShouldProcess) habilita previsualización; ShouldProcess protege escritura; Pester describe casos de prueba, no valida por tener instalación; destino ya existente se protege.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Recupera [objetos y CSV](05-filtra-objetos-y-exporta-csv.md), [errores](07-distingue-una-salida-de-un-error.md) y [WhatIf](10-previsualiza-cambios-y-cuida-credenciales.md). Una función avanzada utiliza `[CmdletBinding(SupportsShouldProcess)]`: los corchetes delimitan el atributo y los paréntesis sus opciones; SupportsShouldProcess añade los parámetros WhatIf y Confirm. `param(...)` declara entradas entre paréntesis, `[Parameter(Mandatory)]` exige un valor y `[string]` indica texto. La coma separa parámetros o propiedades; el signo dólar identifica variables, y el punto accede a propiedades o métodos. `$PSCmdlet.ShouldProcess($Destino,'Crear inventario')` consulta si se autoriza la acción y devuelve verdadero o falso. `-WhatIf` anuncia la operación y hace que esta condición no permita escribir. Si un comando no implementa correctamente esa protección, el modo de revisión no lo vuelve seguro por sí solo.

`Get-ChildItem -LiteralPath $Origen -File` enumera solo archivos por su ruta exacta; `Select-Object Name,Length` toma sus propiedades. `-ErrorAction Stop` convierte errores de lectura/escritura no terminantes en errores que interrumpen el comando. `@(...)` reúne la salida como colección aun si solo hay un elemento. `Sort-Object Name` permite un orden estable. `Test-Path -LiteralPath` comprueba existencia; `throw` detiene con un mensaje; las llaves contienen bloques. `[pscustomobject]@{...}` construye un objeto mediante pares propiedad = valor. El signo igual asigna valores y el punto accede a Count, número de elementos. La tubería `|` pasa objetos de un comando al siguiente. `Export-Csv -NoTypeInformation -NoClobber` escribe CSV sin encabezado de tipo y sin sobrescribir un archivo existente. Se guardará el CSV fuera de la carpeta de entrada.

Pester es un módulo de pruebas. Verifica si ya existe con `Get-Module -ListAvailable Pester`; `-ListAvailable` busca módulos disponibles aunque no estén cargados. El ejemplo de pruebas de la solución requiere Pester 5. Si no lo tienes, realiza los casos manuales y marca la ejecución automatizada pendiente. No cambies políticas de ejecución ni instales módulos externos sin revisar su procedencia. `Describe` agrupa casos; `BeforeAll` carga la función antes de las pruebas; `It` define un caso y `Should -Be` o `Should -BeFalse` comparan el resultado. El directorio temporal aislado `TestDrive:` lo crea Pester. La notación `. archivo.ps1` (punto y espacio) carga las funciones del archivo en la sesión actual; `Join-Path` une directorio y nombre. `$PSScriptRoot` señala la carpeta del archivo de prueba. `Invoke-Pester -Path` ejecuta pruebas en la ruta indicada.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Previsualiza cambios → Prueba con Pester → Registra evidencia](../assets/14-recorrido.svg)

</details>

## ¿Por qué?

Un inventario útil debe poder comprobarse; la simulación no puede afirmar que guardó un archivo que no existe.

## ¿Para qué?

Construir un comando reutilizable que devuelve un objeto de resultado y solo escribe tras pasar el control de acción.

## ¿Cómo?

Crea una carpeta de práctica con subcarpeta muestras y dos archivos de texto. Guarda el siguiente código como `inventario.ps1` usando un editor. El archivo define una función; no ejecuta el inventario por sí solo.

```powershell
function New-Inventario {
    [CmdletBinding(SupportsShouldProcess)]
    param(
        [Parameter(Mandatory)][string]$Origen,
        [Parameter(Mandatory)][string]$Destino
    )
    if (Test-Path -LiteralPath $Destino) {
        throw 'El informe ya existe; elige otro nombre.'
    }
    $filas = @(Get-ChildItem -LiteralPath $Origen -File -ErrorAction Stop |
        Sort-Object Name | Select-Object Name,Length)
    $estado = 'Sin escritura'
    if ($PSCmdlet.ShouldProcess($Destino, 'Crear inventario')) {
        $filas | Export-Csv -LiteralPath $Destino -NoTypeInformation -NoClobber -ErrorAction Stop
        $estado = 'Guardado'
    }
    [pscustomobject]@{
        Estado = $estado
        Archivos = $filas.Count
        Destino = $Destino
    }
}
```

Para simplificar, el ejercicio exige al menos un archivo de entrada. Desde la consola situada en la carpeta de práctica, carga el archivo y simula:

```powershell
. ./inventario.ps1
New-Inventario -Origen ./muestras -Destino ./informe.csv -WhatIf
Test-Path -LiteralPath ./informe.csv
```

<details>
<summary>Comprueba después de predecir</summary>

Las opciones `-Origen` y `-Destino` reciben las rutas declaradas. La salida esperada es estado Sin escritura, Archivos 2 y False para existencia del informe. Repite sin WhatIf únicamente en el laboratorio:

</details>

```powershell
New-Inventario -Origen ./muestras -Destino ./informe.csv
Import-Csv -LiteralPath ./informe.csv
```

<details>
<summary>Abre después de registrar tu predicción</summary>

`Import-Csv` lee el informe como objetos. Espera Guardado y dos filas. Una tercera ejecución con el mismo destino debe fallar sin sobrescribir. Si el origen no existe o no se puede leer, el comando debe mostrar un error y no anunciar éxito. Guarda los resultados de las cuatro pruebas y revisa que ningún archivo de entrada haya cambiado.

</details>

## ¿Cuándo usarlo?

Al preparar pequeños comandos administrativos verificables, antes de confiar en ellos con datos reales. El resultado describe el inventario, no certifica una copia de seguridad ni sustituye la revisión de permisos.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Diseña inventario de laboratorio con dos archivos; presenta plan de pruebas normal y WhatIf. | Planifica caso normal y WhatIf, con recuento y destino como evidencias. |
| Intermedio | Tres archivos con extensiones distintas; añade Extension y compara un CSV nuevo con fuente, conserva WhatIf. | El CSV incluye las tres propiedades, conserva los tres originales y supera previsualización. |
| Difícil | En carpetas desechables prueba WhatIf, destino previamente ocupado y caso nuevo válido; escribe evidencia de contenido antes/después y registra pruebas Pester solo si ejecutadas. | Comprueba por separado ausencia de escritura, protección de destino ocupado y creación nueva; no afirma Pester si no lo ejecutó. |

[Pistas progresivas](../practicas/14-pistas.md) · [Rectifica tus resultados](../practicas/14-rectifica-tu-solucion.md)

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. CmdletBinding(SupportsShouldProcess) habilita previsualización. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Prepara un nuevo caso: tres archivos ficticios de la sección de mantenimiento, dos del mismo nombre base con extensiones distintas. Crea una variante que incluya las propiedades Name, Length y Extension, guarde el CSV con otro nombre y devuelva el total. Mantén WhatIf y la protección de destino existente. Escribe pruebas Pester para simulación, salida normal, destino existente y origen inexistente. Usa rutas desechables y conserva un registro con fecha, versión de PowerShell, versión de Pester, caso, resultado esperado y observado. Si falta Pester, ejecuta manualmente y no marques su prueba automática como pasada.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución en PowerShell y Pester pendiente.

[CmdletBinding](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute) · [ShouldProcess](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced_methods) · [Pester](https://pester.dev/docs/commands/Should) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/).

[← Anterior](13-practica-intermedia-identifica-duplicados.md) · [Volver al índice →](README.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Con dos archivos ficticios, explica tres casos separados: WhatIf, destino ocupado y destino libre; anota evidencia esperada. Explica qué evidencias diferencian las tres condiciones.
- **7 días:** Para a.txt=AB,b.log=C, prepara escenarios WhatIf, salida externa nueva y destino ya existente; exige evidencia de nombre, tamaño y conservación.
- **30 días:** Un CSV guarda tamaño pero se escribió en origen, y un destino ocupado desapareció. Diagnostica ambas violaciones y diseña pruebas de no modificación sin usar datos reales.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-14).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../evaluaciones/EVALUACIONES.md#recuperacion-3) desde esa fecha. No empiezan al leer una lección previa.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

Para la evaluación acumulativa, entrega además una tabla de casos nuevos de los capítulos que acabas de combinar, y una explicación de los límites del proyecto. No uses el ejemplo resuelto como prueba de autonomía.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Antes de continuar: evaluación del módulo 3

Acabas de practicar Cmdlet avanzado, SupportsShouldProcess y pruebas. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../evaluaciones/EVALUACIONES.md#modulo-3) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](14-practica-avanzada-comando-de-revision-auditable.md) y repite la [recuperación del módulo](../evaluaciones/EVALUACIONES.md#recuperacion-3).
