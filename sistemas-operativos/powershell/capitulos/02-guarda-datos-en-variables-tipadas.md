# 02 · Guarda datos en variables tipadas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar

En una sala, `007` es una etiqueta; `12` es una cantidad. Si tratas ambas como números, puedes perder los ceros del código. En PowerShell, una **variable** es un nombre que empieza por `$` y guarda un dato. Pondrás `[string]` para conservar texto, `[int]` para hacer cuentas con enteros y `[bool]` para guardar verdadero o falso. Verás en la consola cómo el tipo cambia el resultado, sin editar archivos.

## ¿Por qué?

El código de una sala y su número de plazas parecen números, pero no se usan igual: en la sala «007» los ceros forman parte del código; con las plazas sí quieres hacer cuentas.

## ¿Para qué?

Elegir texto, números enteros y valores de verdadero o falso según su función. Distinguir una variable con tipo fijo de una conversión puntual.

## ¿Cómo?

![Código como texto, plazas como entero y estado como booleano](../assets/02-recorrido.svg)

Abre una sesión de PowerShell moderno (`pwsh`). No se leen archivos ni se necesitan permisos especiales.

```powershell
[string]$codigoSala = '007'
[int]$plazasLibres = '12'
[bool]$estaAbierta = $false

$plazasLibres = $plazasLibres + 3
"Código: $codigoSala"
"Plazas: $plazasLibres"
"Abierta: $estaAbierta"
$plazasLibres.GetType().Name
```

**Resultado esperado:** el código conserva `007`; hay `15` plazas y el estado dice `False`. El tipo de las plazas es `Int32`.

- `[int]$plazasLibres` declara una restricción: la asignación de `'12'` funciona porque el texto se puede convertir en entero. Una asignación como `'doce'` produce un error.
- Una conversión puntual, `[int]$entrada`, crea un valor numérico sin cambiar por sí sola el tipo de `$entrada`.
- Escribe `$false` sin comillas. Convertir una cadena no vacía como `'False'` a `[bool]` da `True`: se evalúa si tiene contenido, no qué palabra contiene.

## ¿Cuándo usarlo?

Con límites, conteos y estados que usarás en operaciones o condiciones. Guarda identificadores como texto cuando su formato importa. El tipo comprueba si es un entero; no impide por sí solo que asignes un número negativo.

### Practica y comprueba

Un estante tiene código `004`, cuatro cupos libres y está habilitado. Declara tres variables, suma dos cupos y muestra su ficha. Comprueba que el código no se vuelva `4`.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.

[Variables](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_variables?view=powershell-7.5) · [Conversión de tipos](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_type_conversion?view=powershell-7.5)

[← 01 · Objetos](01-reconoce-la-consola-y-sus-objetos.md) · [03 · Operadores, colecciones y condiciones →](03-compara-colecciones-y-toma-decisiones.md)
