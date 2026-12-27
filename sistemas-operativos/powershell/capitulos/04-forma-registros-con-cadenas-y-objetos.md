# 04 · Forma registros con cadenas y objetos

[Portada](../README.md) · [Capítulos](README.md) · [Anterior](03-compara-colecciones-y-toma-decisiones.md) · [Siguiente](05-filtra-objetos-y-exporta-csv.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué diferencia hay entre variable texto y objeto con varias propiedades? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Comillas simples evitan interpolar $, dobles la permiten. .Trim() quita extremos. [pscustomobject] y @{ } construyen un objeto; el punto accede a propiedades, -lt compara menor.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

«Huerta escolar: 3 materiales» es fácil de leer, pero si el programa debe decidir si repone materiales necesita distinguir el nombre del conteo. `.Trim()` limpia espacios de los extremos de una cadena. Las comillas simples dejan el nombre de la variable tal cual y las dobles insertan su valor. `@{...}` asocia claves con valores; `[pscustomobject]` crea un registro con propiedades como `Nombre` y `Materiales`.

## ¿Por qué?

Un mensaje como «Huerta escolar: 3 materiales» sirve para leerlo, pero no para filtrar por cantidad sin volver a separar el texto.

## ¿Para qué?

Normalizar texto, asociar campos con valores y construir un objeto que se pueda filtrar por sus propiedades.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Limpia el texto → Define los campos → Crea un objeto](../assets/04-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** `Literal: $nombre` conserva el signo dólar; `Nombre: Huerta escolar` no contiene los espacios de los extremos. La zona es Norte, materiales es 3 y la última salida termina en `True`.

</details>

## ¿Cuándo usarlo?

Usa cadenas para mostrar mensajes, tablas hash para buscar un valor por su clave y objetos para enviar registros a otros comandos. No conviertas los datos en un texto de presentación si todavía necesitas filtrarlos.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Forma registro de «  Norte » con cantidad 4 y mínimo 5. | El nombre se muestra sin espacios exteriores y el estado depende del mínimo. |
| Intermedio | Registro « Taller » con zona Centro, cantidad 5 y mínimo 5; compara el estado al reducir a 4. | Mantiene nombre y zona y distingue el caso justo en el límite del inferior. |
| Difícil | Dos fichas ficticias con nombres y zonas iguales pero cantidades 0 y 9; marca bajo mínimo 3 y muestra los campos sin modificar registros originales. | Cada ficha conserva sus propiedades y la marca se calcula independientemente según el umbral. |

[Pistas progresivas](../practicas/04-pistas.md) · [Rectifica tus resultados](../practicas/04-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Comillas simples evitan interpolar $, dobles la permiten. .Trim() quita extremos. [pscustomobject] y @{ } construyen un objeto. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

Crea un registro para `  Taller de lectura `, zona `Este`, 5 materiales y mínimo 5. Conserva la regla «por debajo» (`-lt`) y comprueba el resultado.

Con 5 materiales y un mínimo de 5, decide qué estado esperas sin modificar -lt. Comprueba también que desaparezcan los espacios de los extremos del nombre.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se encontró `pwsh` en el entorno de revisión.

[Comillas](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_quoting_rules) · [Tablas hash](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_hash_tables) · [Objetos personalizados](https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_pscustomobject) · [GoalKicker: 9–11 y 16–17](https://goalkicker.com/PowerShellBook/)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Crea registro "  Sur " de 3 unidades y mínimo 3; predice estado y nombre limpio, cambia solo unidades a 2.
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a Trim y PSCustomObject.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 05](05-filtra-objetos-y-exporta-csv.md) cuando hayas terminado las prácticas.
