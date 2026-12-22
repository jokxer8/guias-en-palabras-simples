# 12 · Práctica fácil: inventaría archivos

Tienes que entregar una lista de archivos de una carpeta, pero no quieres modificarlos. En lugar de copiar nombres desde el explorador, usarás los objetos que PowerShell devuelve y guardarás sus propiedades en un informe separado.

## Antes de empezar

Prepara manualmente una carpeta nueva de práctica que contenga una subcarpeta `muestras`. Dentro de esta última crea con el editor dos archivos sencillos: `nota.txt` vacío y `registro.txt` con texto. No uses archivos importantes. Abre la terminal PowerShell en la carpeta padre. `.` al inicio de una ruta indica la carpeta actual; `/` separa carpetas. `Get-ChildItem` lista elementos, `-LiteralPath` recibe la ruta exacta y `-File` incluye archivos solamente. `|` pasa objetos; `Select-Object Name,Length` conserva nombre y número de bytes (coma separa propiedades). `$inventario` es una variable; `=` guarda el resultado; `@(...)` reúne resultados en una colección incluso cuando hay cero o uno; el punto accede a `Count`, la cantidad. `Export-Csv` guarda una tabla de objetos, `-LiteralPath` determina dónde, `-NoTypeInformation` omite la fila de tipo. Verifica que el archivo de salida no exista antes de escribirlo. `./inventario.csv` es el nombre de salida de práctica, no un archivo dentro de muestras.

![Prepara carpeta de ensayo → Filtra y cuenta → Comprueba el inventario](../assets/12-recorrido.svg)

## ¿Por qué?

Para revisar qué archivos hay sin alterar los originales.

## ¿Para qué?

Crear una lista por nombre y tamaño, comprobar el número de registros y exportarla.

## ¿Cómo?

Predice el número de elementos y qué archivo tiene cero bytes. Ejecuta desde la carpeta de práctica, no desde tus documentos:

```powershell
$inventario = @(Get-ChildItem -LiteralPath ./muestras -File | Select-Object Name,Length)
$inventario
$inventario.Count
$inventario | Export-Csv -LiteralPath ./inventario.csv -NoTypeInformation
```

La primera línea guarda objetos, la segunda los muestra y la tercera debe indicar 2. En el informe debe aparecer `nota.txt` con 0 bytes (comprueba que realmente esté vacío) y `registro.txt` con un tamaño mayor. La cuarta línea crea un CSV fuera de la subcarpeta inventariada; por eso el propio informe no entra en el inventario. Si el conteo difiere, revisa la ubicación y el número de archivos; si una orden falla, mira el primer mensaje antes de repetirla. No sobrescribas un informe que quieras conservar.

## ¿Cuándo usarlo?

Al revisar carpetas de ensayo, preparar un registro previo a una copia o practicar automatización sin modificar archivos originales.

## Practica y comprueba

En una carpeta nueva inventa tres archivos: `a.txt` vacío, `b.txt` y `c.txt` con texto distinto. Resuelve los retos con lo aprendido:

| Reto | Bloques | Evidencia |
|---|---|---|
| P1 | 01–03: versión, variables, filtros y condiciones | Identifica versión y predice 3 objetos |
| P2 | 04–05: propiedades, registros y CSV | Nombres y tamaños; CSV fuera de muestras |
| P3 | 06–09: módulos, errores, archivos JSON y trabajos | Explica cómo reutilizarías el procedimiento y cómo distinguirías una salida vacía de un error; señala qué sería un trabajo en segundo plano |
| P4 | 10–11: previsualización, credenciales, comprobación de comandos | Describe por qué no cambias archivos; verifica que los comandos existen |

Crea el informe y comprueba el número de filas de datos.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se ejecutaron estas instrucciones en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem) · [Export-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/export-csv) · [Group-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/group-object) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/).

[← Anterior](11-comprueba-version-y-comandos-disponibles.md) · [Siguiente →](13-practica-intermedia-identifica-duplicados.md)
