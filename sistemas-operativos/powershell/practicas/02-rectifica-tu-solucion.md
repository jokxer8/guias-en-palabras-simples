# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-guarda-datos-en-variables-tipadas.md) · [Pistas](02-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Tipos</summary>

[string]$codigo='003'; [int]$unidades=4; [bool]$habilitado=$true. Comprueba GetType().Name: String, Int32, Boolean. No declares el código como int.

</details>

<details>
<summary>Intermedia · Suma</summary>

Resultado 007,5,false. Si el código se muestra 7, revisa si se asignó número sin conservar texto; comprueba String.

</details>

<details>
<summary>Difícil · Cero</summary>

Se espera String 0012, Int32 2, Boolean False. Si se convierte cadena no vacía a bool puede resultar verdadero; usa $false, no 'false'. Coteja tipos reales.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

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

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
