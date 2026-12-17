# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md) · [Pistas](03-pistas.md)

```powershell
[int[]]$tamanosMiB = @(0, 5, 8, 9)
$coincidencias = 0

foreach ($tamano in $tamanosMiB) {
    if (($tamano -ge 5) -and ($tamano -le 8)) {
        $coincidencias = $coincidencias + 1
        "Coincide: $tamano MiB"
    }
}
"Total: $coincidencias"
```

Deben aparecer las líneas `Coincide: 5 MiB`, `Coincide: 8 MiB` y `Total: 2`. Con `-gt` o `-lt` sin igualdad perderías el borde correspondiente. Con una lista vacía, el recorrido no se ejecuta y el total queda en cero.

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.
