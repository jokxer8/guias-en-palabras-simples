# 07 · Distingue una salida de un error

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## ¿Por qué?

Una automatización puede parecer exitosa aunque el archivo que necesita no se pueda leer.

## ¿Para qué?

`try` intenta una operación; `catch` reacciona a un error terminante; `finally` corre al salir del bloque. `-ErrorAction Stop` hace que el fallo de `Get-Content` llegue a `catch`.

## ¿Cómo?

![Intenta leer → Distingue éxito y fallo → Comprueba ambos casos](../assets/07-recorrido.svg)

Abre PowerShell 7. Las rutas se generan en una carpeta temporal propia, sin usar archivos de trabajo. Copia el bloque completo: la prueba crea un caso correcto y uno sin archivo. `Write-Verbose` manda detalle a otro flujo, de modo que el estado siga siendo fácil de comprobar.

```powershell
function Get-EstadoLectura {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$Ruta)
    try {
        Get-Content -LiteralPath $Ruta -ErrorAction Stop | Out-Null
        'legible'
    } catch {
        Write-Verbose $_.Exception.Message
        'no legible'
    } finally {
        Write-Verbose 'Fin de la comprobacion'
    }
}

$carpeta = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $carpeta -ErrorAction Stop | Out-Null
$existente = Join-Path $carpeta 'muestra.txt'
$ausente = Join-Path $carpeta 'no-existe.txt'
Set-Content -LiteralPath $existente -Value 'dato ficticio'

$bien = Get-EstadoLectura -Ruta $existente
$mal = Get-EstadoLectura -Ruta $ausente
if ($bien -ne 'legible' -or $mal -ne 'no legible') {
    throw 'La prueba no pasó'
}
'2 comprobaciones correctas'
```

**Resultado esperado:** `2 comprobaciones correctas`. El archivo ficticio queda en la carpeta que muestra `$carpeta`. Puedes borrar esa carpeta temporal desde el explorador al terminar.

## ¿Cuándo usarlo?

Cuando necesites transformar un fallo esperado en un estado que otro paso pueda manejar. En un script real, diferencia «archivo ausente» de otros errores si requieren acciones distintas.

## Practica y comprueba

Repite la lectura ausente con mensajes detallados, sin cambiar el estado capturado.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PowerShell 7 pendiente.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 22, 47, 56 y 66.

[← Anterior](06-reutiliza-un-calculo-con-un-modulo.md) · [Lo que sigue →](../PLAN-MAESTRO.md)
