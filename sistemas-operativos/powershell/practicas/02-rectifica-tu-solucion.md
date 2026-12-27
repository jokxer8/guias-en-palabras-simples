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


## Rectificación de los tres retos 3.0

003 y 007 conservan ceros, plazas 5; 0012 no es idéntico a 12. El estado sigue False. Consulta GetType().Name; la suma solo en el entero.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/02-guarda-datos-en-variables-tipadas.md)
