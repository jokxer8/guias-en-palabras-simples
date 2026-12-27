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


## Rectificación de los tres retos 3.0

Mayor que 4 solo 6. Intervalo 5,7,8. Último caso 3 inferiores, 2 desde 5, ambos 0 para lista vacía. El borde se incluye con -ge/-le.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/03-compara-colecciones-y-toma-decisiones.md)
