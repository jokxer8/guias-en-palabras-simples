# 08 · Lee archivos y respuestas JSON de prueba

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un servicio puede responder «Catálogo, disponible». No necesitas conectarte a internet para aprender a leer esa respuesta: primero simularás la misma estructura con un archivo propio.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Cómo distingues tipo lógico de texto? Qué significa capturar un error? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** JSON usa llaves para objeto y comas entre campos; sin comillas false es booleano; ConvertFrom-Json interpreta; propiedades por punto, Get-Content -Raw devuelve texto completo.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Las piezas antes de escribir

- **JSON** es texto organizado. En `{"servicio":"Catalogo","disponible":true}` las llaves encierran el registro, los dos puntos unen nombre y valor, y la coma separa campos. Las comillas dobles indican texto; `true` sin comillas indica sí, no la palabra «true».
- Como en el 05, `$` marca una variable, `=` le asigna un valor y `Join-Path` une una carpeta y un nombre. `$HOME` apunta a tu carpeta personal. Las comillas simples exteriores de PowerShell conservan el JSON literal, incluidas sus comillas dobles.
- `New-Item -ItemType Directory -Path` crea una carpeta. Las opciones que empiezan por `-` indican qué crear y dónde. `Out-Null` oculta la salida de creación, no los errores. `Set-Content -LiteralPath ... -Value ...` guarda texto en la ruta exacta. `Get-Content -Raw` recupera el archivo como una sola cadena de texto.
- `|` pasa el resultado entre órdenes y `ConvertFrom-Json` convierte el texto en un objeto. El punto en `$respuesta.servicio` significa «lee la propiedad `servicio`». Escribe todo en PowerShell 7, no dentro del archivo JSON.

## ¿Por qué?

Una respuesta procesable tiene campos con nombres; así puedes tomar un dato sin buscarlo a ojo en una frase.

## ¿Para qué?

Leer un archivo JSON como un objeto y reconocer cuándo una consulta local podría devolver la misma clase de información.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Guarda una muestra → Convierte el JSON → Consulta una propiedad](../assets/08-recorrido.svg)

</details>

Decide qué propiedad debería mostrar `True`. Usa una carpeta de práctica nueva: si `demo-json-08` existe, elige otro nombre antes de empezar para evitar sobrescribir un archivo. Ejecuta primero las dos líneas de carpeta; si hay un error, no sigas.

```powershell
$carpeta = Join-Path $HOME 'demo-json-08'
New-Item -ItemType Directory -Path $carpeta | Out-Null
$ruta = Join-Path $carpeta 'estado.json'
$json = '{"servicio":"Catalogo","disponible":true}'
Set-Content -LiteralPath $ruta -Value $json
$respuesta = Get-Content -LiteralPath $ruta -Raw | ConvertFrom-Json
$respuesta.servicio
$respuesta.disponible
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** Sale `Catalogo` y luego `True`. Si el texto no tiene una coma entre los campos, `ConvertFrom-Json` marca error: eso no significa que el servicio esté apagado. Si ya tienes un servicio de práctica autorizado que devuelve ese mismo JSON, `Invoke-RestMethod -Uri 'http://127.0.0.1:8080/estado'` consulta únicamente ese endpoint local y puede interpretar su respuesta como un objeto. `-Uri` indica la dirección; `127.0.0.1` es tu equipo y `8080` el puerto del servicio de ejemplo. No lo ejecutes si no configuraste ese servicio o no usa ese puerto: el archivo basta para completar el capítulo. [Referencia de la consulta local](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/invoke-restmethod).

</details>

## ¿Cuándo usarlo?

Para ensayar qué haría un guion con la respuesta de un servicio sin depender de que el servidor esté listo. No uses respuestas reales con credenciales.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Interpreta {"sala":"Arte","abierta":false}; muestra sala y estado. | Presenta la propiedad sala y el tipo lógico de abierta. |
| Intermedio | Prepara JSON con 2 libros y disponible true; cambia a false y comprueba propiedades y tipos. | Se conserva el conteo al cambiar únicamente disponibilidad; acredita los tipos de ambas propiedades. |
| Difícil | Tres textos ficticios: válido, false entre comillas y texto sin coma. Registra interpretación/error sin deducir estado de un servidor. | Distingue JSON válido, texto lógico entre comillas y sintaxis inválida; no deduce caída de servicio. |

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tus resultados](../practicas/08-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. JSON usa llaves para objeto y comas entre campos. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Diseña un archivo de estado ficticio de una biblioteca con nombre y disponibilidad negativa. Predice qué cambia al guardar `false` sin comillas y qué tipo de dato usarías para contar dos libros disponibles.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: el entorno de revisión no tiene PowerShell 7.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/convertfrom-json) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 30–31,46,54.

[← Anterior](07-distingue-una-salida-de-un-error.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Analiza {"abierta":true,"plazas":0} frente a {"abierta":"true","plazas":0}, compara tipo y valor.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a ConvertFrom-Json y tipos.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 09](09-ejecuta-y-revisa-trabajos-de-prueba.md) cuando hayas terminado las prácticas.
