# 03 · Rectifica tu solución

[Capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md) · [Pistas](03-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Estrictamente mayor</summary>

Solo 6; recuento 1. Si sale 4 y 6 usaste -ge, contrasta la igualdad.

</details>

<details>
<summary>Intermedia · Intervalo</summary>

5,7,8; recuento 3. Si hay cinco, quizá usaste -or; 2 y 10 detectan ese error.

</details>

<details>
<summary>Difícil · Partición</summary>

0,1,4: 3; 5,9: 2. Lista vacía: 0/0; si contadores arrastran 3 y 2 reinícialos por ensayo. Total 5 antes,0 después.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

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

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
