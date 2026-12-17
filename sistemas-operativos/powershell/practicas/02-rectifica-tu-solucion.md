# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-guarda-datos-en-variables-tipadas.md) · [Pistas](02-pistas.md)

```powershell
[string]$codigoEstante = '004'
[int]$cuposLibres = 4
[bool]$habilitado = $true
$cuposLibres = $cuposLibres + 2
"Código: $codigoEstante | Cupos: $cuposLibres | Habilitado: $habilitado"
```

La ficha esperada es `Código: 004 | Cupos: 6 | Habilitado: True`. Si aparece `4` como código, probablemente lo guardaste como número. Que el campo sea entero no evita cupos negativos; verifica el rango antes de usar datos reales.

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.
