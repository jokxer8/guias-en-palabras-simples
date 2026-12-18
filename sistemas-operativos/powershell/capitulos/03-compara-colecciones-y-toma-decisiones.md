# 03 · Operadores, colecciones y condiciones

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## ¿Por qué?

Con una lista de tamaños puedes detectar archivos que exceden un límite sin inspeccionarlos uno por uno.

## ¿Para qué?

Separar cálculos, comparaciones y decisiones. Recorrer una colección con `foreach` y escoger entre `if` y `else` sin modificar ningún archivo.

## ¿Cómo?

![Tamaños, comparación con el límite y conteo de alertas](../assets/03-recorrido.svg)

En PowerShell moderno (`pwsh`), usa una colección de tamaños ficticios en MiB. El valor que coincide exactamente con el límite debe quedar permitido.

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

**Resultado esperado:** 3 y 5 MiB están dentro del límite, 9 MiB se marca para revisar. El total es `Alertas: 1`.

`@` delante de los paréntesis forma una colección; `[int[]]` indica que sus elementos son enteros. En cada vuelta se compara un solo número: `-gt` significa mayor que, `-ge` mayor o igual y `-eq` igual. `=` guarda el valor y `+` suma. Para combinar condiciones, usa `-and` cuando ambas deban cumplirse; para saber si una colección contiene un valor, escribe `$tamanosMiB -contains 5` (aquí el resultado esperado es `True`).

## ¿Cuándo usarlo?

Para comprobar límites, detectar casos que requieren atención y construir resúmenes de varias mediciones. Mantén iguales las unidades y decide antes cómo tratar el límite exacto.

### Practica y comprueba

Cambia la lista a `@(0, 5, 8, 9)`. Necesitas contar solo tamaños entre 5 y 8 **inclusive**. Muestra cada coincidencia y el total. No cuentes los demás valores.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** revisión documental. Ejecución en PowerShell pendiente: no se encontró `pwsh` en el entorno de revisión.

[Arrays](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_arrays?view=powershell-7.5) · [Comparación](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_comparison_operators?view=powershell-7.5) · [Operadores lógicos](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_logical_operators?view=powershell-7.5) · [Condiciones](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_if?view=powershell-7.5)

[← 02 · Variables tipadas](02-guarda-datos-en-variables-tipadas.md) · [04 · Forma registros con cadenas y objetos →](04-forma-registros-con-cadenas-y-objetos.md)
