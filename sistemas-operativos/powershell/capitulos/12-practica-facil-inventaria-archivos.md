# 12 · Práctica fácil: inventaría archivos

Tienes que entregar una lista de archivos de una carpeta, pero no quieres modificarlos. En lugar de copiar nombres desde el explorador, usarás los objetos que PowerShell devuelve y guardarás sus propiedades en un informe separado.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Recuerda pipeline, variables, comparaciones y CSV. Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Length es bytes; recuento de objetos no es tamaño; filtro solo recorta vista. Exporta a ubicación nueva para evitar contaminar el propio inventario.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Prepara manualmente una carpeta nueva de práctica que contenga una subcarpeta `muestras`. Dentro de esta última crea con el editor dos archivos sencillos: `nota.txt` vacío y `registro.txt` con texto. No uses archivos importantes. Abre la terminal PowerShell en la carpeta padre. `.` al inicio de una ruta indica la carpeta actual; `/` separa carpetas. `Get-ChildItem` lista elementos, `-LiteralPath` recibe la ruta exacta y `-File` incluye archivos solamente. `|` pasa objetos; `Select-Object Name,Length` conserva nombre y número de bytes (coma separa propiedades). `$inventario` es una variable; `=` guarda el resultado; `@(...)` reúne resultados en una colección incluso cuando hay cero o uno; el punto accede a `Count`, la cantidad. `Export-Csv` guarda una tabla de objetos, `-LiteralPath` determina dónde, `-NoTypeInformation` omite la fila de tipo. Verifica que el archivo de salida no exista antes de escribirlo. `./inventario.csv` es el nombre de salida de práctica, no un archivo dentro de muestras.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Prepara carpeta de ensayo → Filtra y cuenta → Comprueba el inventario](../assets/12-recorrido.svg)

</details>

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

<details>
<summary>Abre después de registrar tu predicción</summary>

La primera línea guarda objetos, la segunda los muestra y la tercera debe indicar 2. En el informe debe aparecer `nota.txt` con 0 bytes (comprueba que realmente esté vacío) y `registro.txt` con un tamaño mayor. La cuarta línea crea un CSV fuera de la subcarpeta inventariada; por eso el propio informe no entra en el inventario. Si el conteo difiere, revisa la ubicación y el número de archivos; si una orden falla, mira el primer mensaje antes de repetirla. No sobrescribas un informe que quieras conservar.

</details>

## ¿Cuándo usarlo?

Al revisar carpetas de ensayo, preparar un registro previo a una copia o practicar automatización sin modificar archivos originales.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Crea dos archivos ASCII y uno vacío; inventaría cantidad y tamaños. | Identifica cada nombre y tamaño, incluido el vacío, con recuento de archivos. |
| Intermedio | Cuatro archivos ficticios, filtra los no vacíos y compara con total original. | El filtro muestra solo no vacíos y se compara con el recuento total inalterado. |
| Difícil | Repite inventario con otra carpeta, un archivo añadido y uno vacío; construye CSV fuera del origen, relee y registra variación y versión. | El CSV está fuera de la carpeta fuente, se reimporta y no se cuenta como archivo de entrada. |

[Pistas progresivas](../practicas/12-pistas.md) · [Rectifica tus resultados](../practicas/12-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Length es bytes. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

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

[← Anterior](11-comprueba-version-y-comandos-disponibles.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Con a.txt=1,b.txt=0,c.txt=2, predice recuento total, no vacíos y tamaño total.
- **7 días:** resuelve la recuperación de [módulo 3](../evaluaciones/EVALUACIONES.md#recuperacion-3), indicando qué parte aplica a Inventario y CSV reproducible.
- **30 días:** completa la transferencia de [módulo 3](../evaluaciones/EVALUACIONES.md#recuperacion-3); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

Para la evaluación acumulativa, entrega además una tabla de casos nuevos de los capítulos que acabas de combinar, y una explicación de los límites del proyecto. No uses el ejemplo resuelto como prueba de autonomía.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 13](13-practica-intermedia-identifica-duplicados.md) cuando hayas terminado las prácticas.
