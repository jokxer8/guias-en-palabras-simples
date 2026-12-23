# Rectifica tu solución · 14

[Volver al enunciado](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md)

Conserva inventario.ps1 del capítulo y cambia `Select-Object Name,Length` por `Select-Object Name,Length,Extension`. Guarda un archivo inventario.Tests.ps1 al lado. `BeforeAll` carga la función; Join-Path une las rutas; `New-Item -ItemType Directory` crea la carpeta; `Set-Content` escribe únicamente archivos ficticios dentro de TestDrive:. `Out-Null` descarta la salida del comando, no sus efectos. El directorio temporal $TestDrive es administrado por Pester. Para comprobar error, pasa un bloque entre llaves a Should -Throw; `Get-Content -Raw` lee el archivo completo como texto.

```powershell
Describe 'Inventario de mantenimiento' {
    BeforeAll {
        . (Join-Path $PSScriptRoot 'inventario.ps1')
        $origen = Join-Path $TestDrive 'muestras'
        New-Item -ItemType Directory -Path $origen | Out-Null
        Set-Content -LiteralPath (Join-Path $origen 'orden.txt') -Value 'A'
        Set-Content -LiteralPath (Join-Path $origen 'orden.csv') -Value 'B'
        Set-Content -LiteralPath (Join-Path $origen 'avisos.txt') -Value 'C'
    }
    It 'simula sin escribir' {
        $destino = Join-Path $TestDrive 'simulado.csv'
        $r = New-Inventario -Origen $origen -Destino $destino -WhatIf
        $r.Estado | Should -Be 'Sin escritura'
        $r.Archivos | Should -Be 3
        Test-Path -LiteralPath $destino | Should -BeFalse
    }
    It 'escribe tres filas' {
        $destino = Join-Path $TestDrive 'real.csv'
        $r = New-Inventario -Origen $origen -Destino $destino
        $r.Estado | Should -Be 'Guardado'
        $filas = @(Import-Csv -LiteralPath $destino)
        $filas.Count | Should -Be 3
        $filas[0].Extension | Should -Be '.txt'
    }
    It 'no sobrescribe un informe existente' {
        $destino = Join-Path $TestDrive 'existente.csv'
        Set-Content -LiteralPath $destino -Value 'Conservar'
        $antes = Get-Content -LiteralPath $destino -Raw
        { New-Inventario -Origen $origen -Destino $destino } | Should -Throw
        Get-Content -LiteralPath $destino -Raw | Should -Be $antes
    }
    It 'falla si no existe el origen' {
        $destino = Join-Path $TestDrive 'fallido.csv'
        $ausente = Join-Path $TestDrive 'ausente'
        { New-Inventario -Origen $ausente -Destino $destino } | Should -Throw
        Test-Path -LiteralPath $destino | Should -BeFalse
    }
}
```

`[0]` selecciona el primer objeto de la colección (orden por nombre, avisos.txt primero), `-Raw` conserva el contenido completo y su salto final. Ejecuta `Invoke-Pester -Path ./inventario.Tests.ps1` únicamente si Pester 5 está disponible. Esperas cuatro casos aprobados, pero no son resultados ejecutados. Para el acta escribe caso, comando, esperado, observado y estado; cualquier prueba no ejecutada queda pendiente. Mantén la entrada intacta y no extrapoles al almacenamiento de producción.
