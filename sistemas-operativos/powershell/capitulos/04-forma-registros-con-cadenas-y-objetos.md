# 04 · Forma registros con cadenas y objetos

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](03-compara-colecciones-y-toma-decisiones.md) · [Siguiente](05-filtra-objetos-y-exporta-csv.md)

## De qué trata este capítulo

«Huerta escolar: 3 materiales» es fácil de leer, pero si el programa debe decidir si repone materiales necesita distinguir el nombre del conteo. `.Trim()` limpia espacios de los extremos de una cadena. Las comillas simples dejan el nombre de la variable tal cual y las dobles insertan su valor. `@{...}` asocia claves con valores; `[pscustomobject]` crea un registro con propiedades como `Nombre` y `Materiales`.

## ¿Por qué?

Un mensaje como «Huerta escolar: 3 materiales» sirve para leerlo, pero no para filtrar por cantidad sin volver a separar el texto.

## ¿Para qué?

Normalizar texto, asociar campos con valores y construir un objeto que se pueda filtrar por sus propiedades.

## ¿Cómo?

![Limpia el texto → Define los campos → Crea un objeto](../assets/04-recorrido.svg)

`[ordered]` conserva el orden en que defines las propiedades del registro. Este ejemplo usa datos ficticios y no escribe archivos.

**Antes de probarlo:** Averigua de dónde sale cada dato antes de ejecutar: `Nombre` es el texto limpio, `Zona` viene de los ajustes y `BajoMinimo` es el resultado de comparar 3 con 5 mediante `-lt` («menor que»).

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

Con 5 materiales y un mínimo de 5, decide qué estado esperas sin modificar -lt. Comprueba también que desaparezcan los espacios de los extremos del nombre.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se encontró `pwsh` en el entorno de revisión.

[Comillas](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_quoting_rules) · [Tablas hash](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_hash_tables) · [Objetos personalizados](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pscustomobject) · [GoalKicker: 9–11 y 16–17](https://goalkicker.com/PowerShellBook/)
