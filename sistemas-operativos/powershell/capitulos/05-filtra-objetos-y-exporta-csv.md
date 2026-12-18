# 05 · Filtra objetos y exporta un CSV

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](04-forma-registros-con-cadenas-y-objetos.md) · [Siguiente tema](../PLAN-MAESTRO.md)

## ¿Por qué?

Si guardas la salida de una tabla visual, es difícil volver a usar sus datos para otro informe.

## ¿Para qué?

Pasar registros por una canalización, conservar solo los que cumplen una condición y guardar las columnas elegidas en un CSV de práctica.

## ¿Cómo?

![Recibe los objetos → Filtra y selecciona → Exporta y vuelve a leer](../assets/05-recorrido.svg)

`Where-Object` filtra; `Select-Object` conserva las propiedades indicadas; `Export-Csv` las guarda y `Import-Csv` permite verificar el archivo. No pongas `Format-Table` antes de exportar: convertiría los registros en instrucciones de presentación. El ejemplo crea una subcarpeta única en el directorio temporal y no modifica archivos existentes. PowerShell mueve principalmente objetos entre cmdlets; una aplicación externa puede recibir o devolver texto, como ocurre normalmente en una canalización de Bash.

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

**Resultado esperado:** El CSV tiene los encabezados `Nombre` y `Cantidad` y un solo registro: Papel, 3. La consola muestra `Filas: 1` y `Resultado: Papel / 3`. Tras `Import-Csv`, los valores vuelven como texto: usa `[int]` al compararlos como cantidades.

## ¿Cuándo usarlo?

Para compartir resultados tabulares o conservar una salida sin guardar datos innecesarios. Si tu otra herramienta espera punto y coma, configura el mismo delimitador al importar y exportar.

### Practica y comprueba

Conserva cantidades de hasta 5 inclusive y verifica el archivo reimportado. Muestra los nombres de todas las coincidencias.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se encontró `pwsh` en el entorno de revisión.

[Canalizaciones](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pipelines) · [Export-Csv](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/export-csv) · [Import-Csv](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/import-csv) · [GoalKicker: 25, 28–29 y 32–34](https://goalkicker.com/PowerShellBook/)
