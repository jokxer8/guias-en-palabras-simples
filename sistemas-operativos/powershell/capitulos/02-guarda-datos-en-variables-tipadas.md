# 02 · Guarda datos en variables tipadas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué es propiedad? Para qué sirve Select-Object? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** [string] y [int] indican tipo; $true/$false son valores lógicos no cadenas, = asigna, + suma, comillas conservan texto literal.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

La sala 007 anuncia 12 plazas libres. Si añades tres sillas, cambian las plazas, no el código de la sala. Una variable es un nombre para utilizar un valor después: empieza por `$` en PowerShell. `=` asigna lo de la derecha, `[string]` guarda texto como `'007'`, `[int]` admite enteros y `[bool]` representa `$true` o `$false` sin comillas. `+` suma números.

## ¿Por qué?

El código de una sala y su número de plazas parecen números, pero no se usan igual: en la sala «007» los ceros forman parte del código; con las plazas sí quieres hacer cuentas.

## ¿Para qué?

Elegir texto, números enteros y valores de verdadero o falso según su función. Distinguir una variable con tipo fijo de una conversión puntual.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Código como texto, plazas como entero y estado como booleano](../assets/02-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** el código conserva `007`; hay `15` plazas y el estado dice `False`. El tipo de las plazas es `Int32`.

</details>

- `[int]$plazasLibres` declara una restricción: la asignación de `'12'` funciona porque el texto se puede convertir en entero. Una asignación como `'doce'` produce un error.
- Una conversión puntual, `[int]$entrada`, crea un valor numérico sin cambiar por sí sola el tipo de `$entrada`.
- Escribe `$false` sin comillas. Convertir una cadena no vacía como `'False'` a `[bool]` da `True`: se evalúa si tiene contenido, no qué palabra contiene.

## ¿Cuándo usarlo?

Con límites, conteos y estados que usarás en operaciones o condiciones. Guarda identificadores como texto cuando su formato importa. El tipo comprueba si es un entero; no impide por sí solo que asignes un número negativo.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Código 003, 4 unidades y habilitado: declara tipos y muestra. | Muestra el código con ceros iniciales y declara tipo entero y booleano para los demás campos. |
| Intermedio | Estante código 007 con 3 plazas y deshabilitado; suma 2, conserva código y comprueba tipo. | La suma solo cambia plazas; el código y estado conservan tipo y valor. |
| Difícil | Tres campos de recibo: 0012 texto, 0 número y false lógico; aumenta unidades a 2, muestra tipos y explica qué perderías al usar entero para código. | El registro conserva texto, complemento entero y estado lógico; explica la pérdida de ceros con tipo incorrecto. |

[Pistas progresivas](../practicas/02-pistas.md) · [Rectifica tus resultados](../practicas/02-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. [string] y [int] indican tipo. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Un estante tiene código `004`, cuatro cupos libres y está habilitado. Declara tres variables, suma dos cupos y muestra su ficha. Comprueba que el código no se vuelva `4`.

Antes de escribir las variables del estante, elige qué tipo necesita cada dato y justifica por qué no sirve usar enteros para todos. Predice el código y la cantidad después de la suma.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.

[Variables](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_variables?view=powershell-7.5) · [Conversión de tipos](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_type_conversion?view=powershell-7.5)

[← 01 · Objetos](01-reconoce-la-consola-y-sus-objetos.md) · [03 · Operadores, colecciones y condiciones →](03-compara-colecciones-y-toma-decisiones.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Declara código "0008", cantidad 1 y activo falso; aumenta cantidad a 4 conservando tipos.
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a Variables tipadas, texto, entero y booleano.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 03](03-compara-colecciones-y-toma-decisiones.md) cuando hayas terminado las prácticas.
