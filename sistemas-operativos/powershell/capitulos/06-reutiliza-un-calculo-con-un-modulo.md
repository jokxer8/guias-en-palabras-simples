# 06 · Reutiliza un cálculo con un módulo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué distingue parámetros de propiedades de objeto? Para qué sirve un tipo? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** function da nombre al cálculo; param declara entradas, atributos restringen valores; .psm1 es un archivo de módulo; Import-Module lo carga solo en sesión y Export-ModuleMember limita miembros visibles.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

Si tienes dos informes con el mismo cálculo y copias la fórmula, corregirla en uno no corrige el otro. Una función reúne instrucciones bajo un nombre; `param(...)` declara qué valores recibe. `Mandatory` pide el dato y `ValidateRange` comprueba su intervalo. Un archivo `.psm1` agrupa funciones como módulo; `Export-ModuleMember` vuelve esta función visible e `Import-Module` la carga en la sesión.

## ¿Por qué?

Si copias el mismo cálculo en varios archivos, al corregir uno puedes dejar los otros con la fórmula anterior.

## ¿Para qué?

Una función recibe valores por parámetros; un módulo agrupa funciones reutilizables. El perfil es un guion de inicio personal: no necesitas tocarlo para esta práctica.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Archivo del módulo → Importa en la sesión → Llama con parámetros](../assets/06-recorrido.svg)

</details>

En PowerShell 7, crea `Totales.psm1` con el editor en una carpeta de práctica y guarda el primer bloque. Abre la consola en la misma carpeta y ejecuta el segundo bloque. Un parámetro con tipo `decimal` es adecuado para este cálculo de cantidades monetarias.

**Antes de probarlo:** La función va en el archivo y las llamadas van en la consola. Predice los dos totales usando cantidad por precio; el cuerpo de la función no cambia entre llamadas.

```powershell
function Get-TotalCompra {
    param(
        [Parameter(Mandatory)][ValidateRange(1,1000)][int]$Cantidad,
        [Parameter(Mandatory)][ValidateRange(0,100000)][decimal]$Precio
    )
    $Cantidad * $Precio
}
Export-ModuleMember -Function Get-TotalCompra
```

```powershell
Import-Module ./Totales.psm1
Get-TotalCompra -Cantidad 3 -Precio 4
Get-TotalCompra -Cantidad 2 -Precio 7
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** 12 y 14 como resultados separados. Puedes ver de dónde viene con `Get-Command Get-TotalCompra` y dónde está el perfil con `$PROFILE`, sin editarlo.

</details>

## ¿Cuándo usarlo?

Para repetir una operación nombrada en proyectos pequeños. Importa explícitamente en cada sesión de trabajo; no cambies el perfil ni la política de ejecución global para ensayar.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Llama al módulo de ejemplo con cantidad 2 y precio 9. | Llama al módulo en una sesión sin editar perfil y registra el valor calculado. |
| Intermedio | Compara llamada cantidad 4 precio 3 con cantidad 0; registra diferencia de validación y cálculo. | Distingue cálculo válido de rechazo por cantidad fuera del intervalo permitido. |
| Difícil | En módulo ficticio nuevo adapta nombre de función para calcular cajas de elementos positivos; prueba 1×2, 3×4 y 0×9; verifica Get-Command sin editar perfil. | Las llamadas del nuevo módulo se identifican con Get-Command y se validan sin modificar políticas. |

[Pistas progresivas](../practicas/06-pistas.md) · [Rectifica tus resultados](../practicas/06-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. function da nombre al cálculo. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Calcula cinco unidades a precio 6 y prueba qué pasa con cantidad 0.

Antes de probar cantidad 0, explica por qué ese caso no equivale a un total válido de cero. Predice también el resultado de cinco unidades a precio 6.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PowerShell 7 pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_modules) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 12–15, 21, 27, 40–44 y 53.

[← Anterior](05-filtra-objetos-y-exporta-csv.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Con función del ejemplo registra llamadas 2×0 y 0×2, justifica cuál se admite y cuál no.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a Función, módulo y validación de parámetros.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 07](07-distingue-una-salida-de-un-error.md) cuando hayas terminado las prácticas.
