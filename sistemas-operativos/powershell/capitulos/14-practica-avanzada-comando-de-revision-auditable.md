# 14 · Práctica avanzada: comando de revisión con WhatIf, Pester y salida auditable

Imagina que una oficina necesita generar un inventario de una carpeta todos los días. La dificultad no es solo enumerar archivos: hace falta saber si se escribió el informe, comprobar que el modo de simulación no escribe nada y guardar evidencia de los casos de prueba. Solo usarás archivos inventados en un directorio desechable.

## Antes de empezar

Recupera [objetos y CSV](05-filtra-objetos-y-exporta-csv.md), [errores](07-distingue-una-salida-de-un-error.md) y [WhatIf](10-previsualiza-cambios-y-cuida-credenciales.md). Una función avanzada utiliza `[CmdletBinding(SupportsShouldProcess)]`: los corchetes delimitan el atributo y los paréntesis sus opciones; SupportsShouldProcess añade los parámetros WhatIf y Confirm. `param(...)` declara entradas entre paréntesis, `[Parameter(Mandatory)]` exige un valor y `[string]` indica texto. La coma separa parámetros o propiedades; el signo dólar identifica variables, y el punto accede a propiedades o métodos. `$PSCmdlet.ShouldProcess($Destino,'Crear inventario')` consulta si se autoriza la acción y devuelve verdadero o falso. `-WhatIf` anuncia la operación y hace que esta condición no permita escribir. Si un comando no implementa correctamente esa protección, el modo de revisión no lo vuelve seguro por sí solo.

`Get-ChildItem -LiteralPath $Origen -File` enumera solo archivos por su ruta exacta; `Select-Object Name,Length` toma sus propiedades. `-ErrorAction Stop` convierte errores de lectura/escritura no terminantes en errores que interrumpen el comando. `@(...)` reúne la salida como colección aun si solo hay un elemento. `Sort-Object Name` permite un orden estable. `Test-Path -LiteralPath` comprueba existencia; `throw` detiene con un mensaje; las llaves contienen bloques. `[pscustomobject]@{...}` construye un objeto mediante pares propiedad = valor. El signo igual asigna valores y el punto accede a Count, número de elementos. La tubería `|` pasa objetos de un comando al siguiente. `Export-Csv -NoTypeInformation -NoClobber` escribe CSV sin encabezado de tipo y sin sobrescribir un archivo existente. Se guardará el CSV fuera de la carpeta de entrada.

Pester es un módulo de pruebas. Verifica si ya existe con `Get-Module -ListAvailable Pester`; `-ListAvailable` busca módulos disponibles aunque no estén cargados. El ejemplo de pruebas de la solución requiere Pester 5. Si no lo tienes, realiza los casos manuales y marca la ejecución automatizada pendiente. No cambies políticas de ejecución ni instales módulos externos sin revisar su procedencia. `Describe` agrupa casos; `BeforeAll` carga la función antes de las pruebas; `It` define un caso y `Should -Be` o `Should -BeFalse` comparan el resultado. El directorio temporal aislado `TestDrive:` lo crea Pester. La notación `. archivo.ps1` (punto y espacio) carga las funciones del archivo en la sesión actual; `Join-Path` une directorio y nombre. `$PSScriptRoot` señala la carpeta del archivo de prueba. `Invoke-Pester -Path` ejecuta pruebas en la ruta indicada.

![Previsualiza cambios → Prueba con Pester → Registra evidencia](../assets/14-recorrido.svg)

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

Las opciones `-Origen` y `-Destino` reciben las rutas declaradas. La salida esperada es estado Sin escritura, Archivos 2 y False para existencia del informe. Repite sin WhatIf únicamente en el laboratorio:

```powershell
New-Inventario -Origen ./muestras -Destino ./informe.csv
Import-Csv -LiteralPath ./informe.csv
```

`Import-Csv` lee el informe como objetos. Espera Guardado y dos filas. Una tercera ejecución con el mismo destino debe fallar sin sobrescribir. Si el origen no existe o no se puede leer, el comando debe mostrar un error y no anunciar éxito. Guarda los resultados de las cuatro pruebas y revisa que ningún archivo de entrada haya cambiado.

## ¿Cuándo usarlo?

Al preparar pequeños comandos administrativos verificables, antes de confiar en ellos con datos reales. El resultado describe el inventario, no certifica una copia de seguridad ni sustituye la revisión de permisos.

## Practica y comprueba

Prepara un nuevo caso: tres archivos ficticios de la sección de mantenimiento, dos del mismo nombre base con extensiones distintas. Crea una variante que incluya las propiedades Name, Length y Extension, guarde el CSV con otro nombre y devuelva el total. Mantén WhatIf y la protección de destino existente. Escribe pruebas Pester para simulación, salida normal, destino existente y origen inexistente. Usa rutas desechables y conserva un registro con fecha, versión de PowerShell, versión de Pester, caso, resultado esperado y observado. Si falta Pester, ejecuta manualmente y no marques su prueba automática como pasada.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución en PowerShell y Pester pendiente.

[CmdletBinding](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_cmdletbindingattribute) · [ShouldProcess](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_functions_advanced_methods) · [Pester](https://pester.dev/docs/commands/Should) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/).

[← Anterior](13-practica-intermedia-identifica-duplicados.md) · [Volver al índice →](README.md)
