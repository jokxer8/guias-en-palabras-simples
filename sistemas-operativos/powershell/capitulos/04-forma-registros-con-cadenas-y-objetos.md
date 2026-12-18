# 04 · Forma registros con cadenas y objetos

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](03-compara-colecciones-y-toma-decisiones.md) · [Siguiente](05-filtra-objetos-y-exporta-csv.md)

## ¿Por qué?

Un mensaje como «Huerta escolar: 3 materiales» sirve para leerlo, pero no para filtrar por cantidad sin volver a separar el texto.

## ¿Para qué?

Normalizar texto, asociar campos con valores y construir un objeto que se pueda filtrar por sus propiedades.

## ¿Cómo?

![Limpia el texto → Define los campos → Crea un objeto](../assets/04-recorrido.svg)

Las comillas simples dejan `$nombre` como texto literal; las dobles expanden una variable. `Trim()` quita espacios de los extremos. Una tabla hash `@{}` guarda pares clave–valor; con `[pscustomobject][ordered]` defines en orden las propiedades del registro. Este ejemplo usa datos ficticios y no escribe archivos.

```powershell
$nombre = '  Huerta escolar  '.Trim()
$ajustes = @{ Zona = 'Norte'; Minimo = 5 }
$registro = [pscustomobject][ordered]@{
    Nombre = $nombre
    Zona = $ajustes['Zona']
    Materiales = 3
    BajoMinimo = 3 -lt $ajustes['Minimo']
}
'Literal: $nombre'
"Nombre: $nombre"
"Zona: $($registro.Zona); materiales: $($registro.Materiales)"
"Está por debajo: $($registro.BajoMinimo)"
```

**Resultado esperado:** `Literal: $nombre` conserva el signo dólar; `Nombre: Huerta escolar` no contiene los espacios de los extremos. La zona es Norte, materiales es 3 y la última salida termina en `True`.

## ¿Cuándo usarlo?

Usa cadenas para mostrar mensajes, tablas hash para buscar un valor por su clave y objetos para enviar registros a otros comandos. No conviertas los datos en un texto de presentación si todavía necesitas filtrarlos.

### Practica y comprueba

Crea un registro para `  Taller de lectura `, zona `Este`, 5 materiales y mínimo 5. Conserva la regla «por debajo» (`-lt`) y comprueba el resultado.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se encontró `pwsh` en el entorno de revisión.

[Comillas](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_quoting_rules) · [Tablas hash](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_hash_tables) · [Objetos personalizados](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pscustomobject) · [GoalKicker: 9–11 y 16–17](https://goalkicker.com/PowerShellBook/)
