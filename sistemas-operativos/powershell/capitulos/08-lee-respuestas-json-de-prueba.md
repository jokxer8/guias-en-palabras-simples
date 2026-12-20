# 08 · Lee archivos y respuestas JSON de prueba

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un servicio puede responder «Catálogo, disponible». No necesitas conectarte a internet para aprender a leer esa respuesta: primero simularás la misma estructura con un archivo propio.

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

![Guarda una muestra → Convierte el JSON → Consulta una propiedad](../assets/08-recorrido.svg)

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

**Resultado esperado:** Sale `Catalogo` y luego `True`. Si el texto no tiene una coma entre los campos, `ConvertFrom-Json` marca error: eso no significa que el servicio esté apagado. Si ya tienes un servicio de práctica autorizado que devuelve ese mismo JSON, `Invoke-RestMethod -Uri 'http://127.0.0.1:8080/estado'` consulta únicamente ese endpoint local y puede interpretar su respuesta como un objeto. `-Uri` indica la dirección; `127.0.0.1` es tu equipo y `8080` el puerto del servicio de ejemplo. No lo ejecutes si no configuraste ese servicio o no usa ese puerto: el archivo basta para completar el capítulo. [Referencia de la consulta local](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/invoke-restmethod).

## ¿Cuándo usarlo?

Para ensayar qué haría un guion con la respuesta de un servicio sin depender de que el servidor esté listo. No uses respuestas reales con credenciales.

## Practica y comprueba

Diseña un archivo de estado ficticio de una biblioteca con nombre y disponibilidad negativa. Predice qué cambia al guardar `false` sin comillas y qué tipo de dato usarías para contar dos libros disponibles.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: el entorno de revisión no tiene PowerShell 7.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/convertfrom-json) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 30–31,46,54.

[← Anterior](07-distingue-una-salida-de-un-error.md) · [Siguiente →](09-ejecuta-y-revisa-trabajos-de-prueba.md)
