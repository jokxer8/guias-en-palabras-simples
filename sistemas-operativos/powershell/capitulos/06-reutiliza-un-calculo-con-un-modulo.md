# 06 · Reutiliza un cálculo con un módulo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Si tienes dos informes con el mismo cálculo y copias la fórmula, corregirla en uno no corrige el otro. Una función reúne instrucciones bajo un nombre; `param(...)` declara qué valores recibe. `Mandatory` pide el dato y `ValidateRange` comprueba su intervalo. Un archivo `.psm1` agrupa funciones como módulo; `Export-ModuleMember` vuelve esta función visible e `Import-Module` la carga en la sesión.

## ¿Por qué?

Si copias el mismo cálculo en varios archivos, al corregir uno puedes dejar los otros con la fórmula anterior.

## ¿Para qué?

Una función recibe valores por parámetros; un módulo agrupa funciones reutilizables. El perfil es un guion de inicio personal: no necesitas tocarlo para esta práctica.

## ¿Cómo?

![Archivo del módulo → Importa en la sesión → Llama con parámetros](../assets/06-recorrido.svg)

En PowerShell 7, crea `Totales.psm1` con el editor en una carpeta de práctica y guarda el primer bloque. Abre la consola en la misma carpeta y ejecuta el segundo bloque. Un parámetro con tipo `decimal` es adecuado para este cálculo de cantidades monetarias.

**Antes de probarlo:** La función va en el archivo y las llamadas van en la consola. Predice los dos totales usando cantidad por precio; el cuerpo de la función no cambia entre llamadas.

```powershell
function Get-TotalCompra {
    param(
        [Parameter(Mandatory)][ValidateRange(1,1000)][int]$Cantidad,
        [Parameter(Mandatory)][ValidateRange(0,100000)][decimal]$Precio
    )
    $Cantidad * $Precio
}
Export-ModuleMember -Function Get-TotalCompra
```

```powershell
Import-Module ./Totales.psm1
Get-TotalCompra -Cantidad 3 -Precio 4
Get-TotalCompra -Cantidad 2 -Precio 7
```

**Resultado esperado:** 12 y 14 como resultados separados. Puedes ver de dónde viene con `Get-Command Get-TotalCompra` y dónde está el perfil con `$PROFILE`, sin editarlo.

## ¿Cuándo usarlo?

Para repetir una operación nombrada en proyectos pequeños. Importa explícitamente en cada sesión de trabajo; no cambies el perfil ni la política de ejecución global para ensayar.

## Practica y comprueba

Calcula cinco unidades a precio 6 y prueba qué pasa con cantidad 0.

Antes de probar cantidad 0, explica por qué ese caso no equivale a un total válido de cero. Predice también el resultado de cinco unidades a precio 6.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PowerShell 7 pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_modules) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 12–15, 21, 27, 40–44 y 53.

[← Anterior](05-filtra-objetos-y-exporta-csv.md) · [Siguiente →](07-distingue-una-salida-de-un-error.md)
