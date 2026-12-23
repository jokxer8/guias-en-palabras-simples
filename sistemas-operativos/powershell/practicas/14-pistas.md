# Pistas · 14

[Volver al enunciado](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md)

1. Cambia solo la lista de propiedades a Name,Length,Extension, no la lógica de seguridad.
2. Prueba primero WhatIf con un archivo de salida inexistente; comprueba existencia con Test-Path.
3. Evita reutilizar rutas de salida entre casos distintos; emplea TestDrive: en Pester.
4. Comprueba errores y no sobrescritura, no solo un mensaje de éxito. Registra la versión real y resultados.
