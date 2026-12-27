# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas iniciales corresponden al caso original; consulta abajo las ampliaciones 3.1. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Inventario de archivos de una biblioteca
**Resolución del caso original:** inventario de cuatro filas: a=0, b=2, c=6 y largo=12. Selección numérica a y b (2 filas); selección textual a, b y largo (3 filas). El texto "12" se ordena antes de "3", aunque 12 es mayor que 3. Select-Object limita vista, no cambia ficheros. Usa Sort-Object Name, Export-Csv a destino nuevo, Import-Csv reimporta texto y Where-Object para contrastar. El límite 3 debe compararse con valores numéricos; la izquierda del operador controla la conversión. Revisa [operadores oficiales](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators?view=powershell-7) y [lectura de CSV](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/import-csv).

En una sesión abierta **en la subcarpeta de los cuatro archivos de práctica**, que no sea la raíz temporal, compara estas dos condiciones. Reutiliza la preparación de carpeta temporal nueva del capítulo 05 para un CSV fuera del origen.

```powershell
[string]$estante = '007'
[int]$limite = 3
$inventario = @(Get-ChildItem -LiteralPath . -File | Sort-Object Name | Select-Object Name,Length)
$salida = Join-Path ([IO.Path]::GetTempPath()) ("repaso-ps-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $salida | Out-Null
$csv = Join-Path $salida 'inventario.csv'
$inventario | Export-Csv -LiteralPath $csv -NoTypeInformation
$releidos = @(Import-Csv -LiteralPath $csv)
$releidos.Count
$releidos[0].Length.GetType().Name
$estante.GetType().Name
$estante
$texto = @($releidos | Where-Object { $_.Length -le '3' })
$numero = @($releidos | Where-Object { ([int]$_.Length) -le $limite })
$texto | Select-Object Name,Length
$texto.Count
$numero | Select-Object Name,Length
$numero.Count
([int]$releidos[0].Length).GetType().Name
```

El CSV de entrada contiene cuatro nombres y cuatro longitudes; el tipo de Length reimportado es String, el convertido es Int32, el código 007 permanece String. Seleccionar no cambia la propiedad almacenada; la conversión en la condición produce el valor numérico utilizado para comparar. No se exige modificar el CSV. Compara además los originales con la tabla preparada: a vacío, b AB, c ABCDEF, largo ABCDEFGHIJKL; las mismas longitudes 0, 2, 6 y 12 antes y después. No ejecutes el ejemplo sobre otro conjunto. La variante textual falla precisamente por largo.txt, aun si las tres longitudes de un solo dígito parecen correctas. En ausencia de PowerShell, este resultado es un contraste razonado y no una ejecución.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Informe de preparación de actividades
**Resolución del caso original:** 3×4=12 y 5×0=0 son válidos; cantidad 0 se rechaza. JSON tiene false lógico, plazas 3 numéricas. Ruta ausente genera error separable con Stop/catch. Trabajo devuelve 3 después de Receive-Job; estado previo variable. Get-Command consulta disponibilidad, WhatIf no renombra. Retira solo el trabajo propio.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 3 · Verificación de respaldos ficticios
**Resolución del caso original:** Al inicio el grupo de coincidencias tiene dos miembros; tras cambiar la copia no se mantienen en el mismo grupo si el nuevo contenido es distinto de todos. WhatIf no crea CSV, caso normal produce tres filas, destino existente falla sin reemplazar. Compara contenido antes/después y protege fuente. La ausencia de Pester deja prueba automatizada pendiente.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.


## Comprobaciones discriminantes y recuperación 3.1

<a id="modulo-1"></a>

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

a=0,b=2,c=6,largo=12,limite=3: seleccionados a,b,limite (3), inventario total 5; directorio no entra. El filtro textual además incluiría largo (4 seleccionados). Detecta -lt por limite ausente, no convertir por largo presente, no usar -File por directorio y contabilizar CSV propio por autoentrada. Código 007 sigue String. Comprueba nombres, tipos, contenido y tamaño según las fichas, sin editar los originales.

[Regresa al enunciado](EVALUACIONES.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

24 h: Length String tras importar, [int] para magnitud; A admite y B rechaza; estante permanece String.

7 días: a,b seleccionados dos, total tres, 003 texto. 30 días: vacío y 5 seleccionados (2), origen tres archivos, CSV externo, comparación entera.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-1).

</details>

<a id="modulo-2"></a>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

Cálculos 12/0/rechazo; primer JSON false Boolean, segundo false String, inválido produce error. Trabajos 3 y 0 pueden terminar correctamente. Cmdlet reconocido no equivale a ejecutado; inventado ausente. WhatIf conserva nombre. Detecta omitir validación o confundir salida vacía con éxito.

[Regresa al enunciado](EVALUACIONES.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

24 h: Cero total válido con cantidad positiva, cantidad cero inválida; cadena false distinta de booleano.

7 días: 9/rechazo, false lógico, trabajo 2, nombre intacto. 30 días: cantidad cero rechazar; precio cero permitido, String false distinto de Boolean; error ausente y trabajo cero correcto separados.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-2).

</details>

<a id="modulo-3"></a>

<details>
<summary>Módulo 3 · Comprueba la competencia concreta</summary>

Grupo a/b al principio; después ninguna coincidencia, total 3 y tamaños iguales 2. Demuestra que tamaño no detecta duplicidad. CSV tres filas de datos con Extension .txt; subcarpeta excluida. WhatIf no crea, destino ocupado conserva centinela, normal fichero nuevo. Ningún original se elimina.

[Regresa al enunciado](EVALUACIONES.md#modulo-3).

</details>

<a id="recuperacion-3"></a>

<details>
<summary>Módulo 3 · Rectificación de recuperación</summary>

24 h: Huellas permiten distinguir contenidos; WhatIf previsualiza sin escribir ni borrar.

7 días: grupo A/B, otros únicos, cuatro archivos, WhatIf sin escritura. 30 días: a/c coinciden inicialmente, después ninguno; tres tamaños iguales y tres archivos; centinela no cambia.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-3).

</details>
