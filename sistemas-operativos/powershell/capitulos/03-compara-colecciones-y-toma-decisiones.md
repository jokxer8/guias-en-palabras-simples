# 03 · Operadores, colecciones y condiciones

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué tipo corresponde a una cantidad? Qué significa True? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** @() crea una colección; [] define tipo de elementos; foreach recorre; -gt, -ge, -le y -eq comparan; -and exige ambos límites y ++ suma uno.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

Con tres tamaños de 3, 5 y 9 MiB, la regla es revisar solo lo que supera 5. `@(...)` reúne valores en una lista y `[int[]]` restringe la lista a enteros. `foreach` toma un elemento en cada vuelta. `if` elige qué hacer si se cumple la condición y `else` qué hacer si no. `-gt` significa mayor que y no incluye el límite; `-ge` sí lo incluye.

## ¿Por qué?

Con una lista de tamaños puedes detectar archivos que exceden un límite sin inspeccionarlos uno por uno.

## ¿Para qué?

Separar cálculos, comparaciones y decisiones. Recorrer una colección con `foreach` y escoger entre `if` y `else` sin modificar ningún archivo.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Tamaños, comparación con el límite y conteo de alertas](../assets/03-recorrido.svg)

</details>

En PowerShell moderno (`pwsh`), usa una colección de tamaños ficticios en MiB. El valor que coincide exactamente con el límite debe quedar permitido.

**Antes de probarlo:** Sigue el contador `$alertas` en papel: empieza en 0, permanece en 0 con 3 y con 5, y sube a 1 con 9. La suma vive dentro del `if`, no fuera.

```powershell
[int[]]$tamanosMiB = @(3, 5, 9)
[int]$limiteMiB = 5
[int]$alertas = 0

foreach ($tamano in $tamanosMiB) {
    if ($tamano -gt $limiteMiB) {
        $alertas = $alertas + 1
        "${tamano} MiB: revisar"
    } else {
        "${tamano} MiB: dentro del límite"
    }
}
"Alertas: $alertas"
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** 3 y 5 MiB están dentro del límite, 9 MiB se marca para revisar. El total es `Alertas: 1`.

</details>

`@` delante de los paréntesis forma una colección; `[int[]]` indica que sus elementos son enteros. En cada vuelta se compara un solo número: `-gt` significa mayor que, `-ge` mayor o igual y `-eq` igual. `=` guarda el valor y `+` suma. Para combinar condiciones, usa `-and` cuando ambas deban cumplirse; para saber si una colección contiene un valor, escribe `$tamanosMiB -contains 5` (aquí el resultado esperado es `True`).

## ¿Cuándo usarlo?

Para comprobar límites, detectar casos que requieren atención y construir resúmenes de varias mediciones. Mantén iguales las unidades y decide antes cómo tratar el límite exacto.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Cuenta números mayores que 4 en 0,4,6. | El conteo incluye solo los estrictamente mayores al límite. |
| Intermedio | En 2,5,7,8,10, cuenta y muestra intervalo inclusivo 5–8. | Clasifica y muestra únicamente valores del intervalo inclusivo y cuenta coincidencias. |
| Difícil | Simula lista de tamaños 0,1,4,5,9; clasifica en abajo de 5 o desde 5, calcula ambos totales y prueba lista vacía. | Los dos conteos cubren todos los elementos y vuelven a cero al probar la colección vacía. |

[Pistas progresivas](../practicas/03-pistas.md) · [Rectifica tus resultados](../practicas/03-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. @() crea una colección. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Cambia la lista a `@(0, 5, 8, 9)`. Necesitas contar solo tamaños entre 5 y 8 **inclusive**. Muestra cada coincidencia y el total. No cuentes los demás valores.

Clasifica 0, 5, 8 y 9 antes de programar el intervalo. Explica qué comparaciones deben cumplirse a la vez y por qué los dos bordes cuentan.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.

[Arrays](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_arrays?view=powershell-7.5) · [Comparación](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_comparison_operators?view=powershell-7.5) · [Operadores lógicos](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_logical_operators?view=powershell-7.5) · [Condiciones](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_if?view=powershell-7.5)

[← 02 · Variables tipadas](02-guarda-datos-en-variables-tipadas.md) · [04 · Forma registros con cadenas y objetos →](04-forma-registros-con-cadenas-y-objetos.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En 2,4,5,9 encuentra mayores de 4; luego cambia a mayores o iguales y compara.
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a Colecciones, -gt/-ge/-le e If.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 04](04-forma-registros-con-cadenas-y-objetos.md) cuando hayas terminado las prácticas.
