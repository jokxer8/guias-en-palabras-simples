# 02 · Guarda datos en variables tipadas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

La sala 007 anuncia 12 plazas libres. Si añades tres sillas, cambian las plazas, no el código de la sala. Una variable es un nombre para utilizar un valor después: empieza por `$` en PowerShell. `=` asigna lo de la derecha, `[string]` guarda texto como `'007'`, `[int]` admite enteros y `[bool]` representa `$true` o `$false` sin comillas. `+` suma números.

## ¿Por qué?

El código de una sala y su número de plazas parecen números, pero no se usan igual: en la sala «007» los ceros forman parte del código; con las plazas sí quieres hacer cuentas.

## ¿Para qué?

Elegir texto, números enteros y valores de verdadero o falso según su función. Distinguir una variable con tipo fijo de una conversión puntual.

## ¿Cómo?

![Código como texto, plazas como entero y estado como booleano](../assets/02-recorrido.svg)

Abre una sesión de PowerShell moderno (`pwsh`). No se leen archivos ni se necesitan permisos especiales.

**Antes de probarlo:** Lee la reasignación de plazas de derecha a izquierda: primero toma el valor anterior y suma 3; después guarda el nuevo resultado. Las comillas dobles de los mensajes permiten mostrar el valor de cada variable.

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

Antes de escribir las variables del estante, elige qué tipo necesita cada dato y justifica por qué no sirve usar enteros para todos. Predice el código y la cantidad después de la suma.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.

[Variables](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_variables?view=powershell-7.5) · [Conversión de tipos](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_type_conversion?view=powershell-7.5)

[← 01 · Objetos](01-reconoce-la-consola-y-sus-objetos.md) · [03 · Operadores, colecciones y condiciones →](03-compara-colecciones-y-toma-decisiones.md)
