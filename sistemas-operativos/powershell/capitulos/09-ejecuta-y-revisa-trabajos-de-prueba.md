# 09 · Ejecuta y revisa un trabajo de prueba

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Quieres contar tres fichas sin detener tu sesión. Un trabajo en segundo plano te permite iniciar una labor y consultar su resultado por separado. No vas a crear una tarea automática.

## Las piezas antes de escribir

- `Start-Job` inicia un trabajo separado en segundo plano. `-ScriptBlock` dice qué debe hacer: las llaves delimitan sus instrucciones. Como en el 03, `@(...)` agrupa varios elementos; las comas separan las tres fichas y las comillas simples delimitan su texto.
- `(...).Count` toma el conjunto y lee cuántos elementos contiene. El punto lee una propiedad, como en el capítulo 08. `+` suma si ambos datos son números, pero aquí combina dos textos. `[string]` convierte el número a texto para unirlo a la etiqueta.
- `$trabajo = ...` conserva el objeto de seguimiento, no el conteo. `$trabajo.State` consulta su estado; `Receive-Job -Job $trabajo -Wait` toma la salida de ese trabajo y espera si aún no terminó. `Remove-Job -Job $trabajo` retira solo ese registro de la sesión cuando acabes.
- Una tarea programada tiene disparador (momento o condición) y acción (lo que se ejecuta). En Windows el Programador de tareas administra ese mecanismo; en Linux depende de la distribución y su configuración. En ambos casos, `Start-Job` es distinto: empieza ahora y no configura una ejecución futura.

## ¿Por qué?

El objeto que te confirma que una labor empezó no es el informe que quieres usar. Ver ambos por separado evita declarar completado algo que apenas arrancó.

## ¿Para qué?

Iniciar una operación pequeña, recoger su resultado y distinguirla de una tarea programada.

## ¿Cómo?

![Inicia un trabajo → Espera su resultado → Distingue programación](../assets/09-recorrido.svg)

Predice qué expresará el estado y qué expresará la línea del informe. Escribe las cuatro instrucciones en PowerShell 7. No requiere permisos de administrador; la operación solo cuenta datos inventados.

```powershell
$trabajo = Start-Job -ScriptBlock { 'Fichas: ' + [string](@('A', 'B', 'C').Count) }
$trabajo.State
Receive-Job -Job $trabajo -Wait
Remove-Job -Job $trabajo
```

**Resultado esperado:** El primer valor puede ser `Running`, `Completed` u otro estado según cuánto haya avanzado; el informe esperado es `Fichas: 3`. Un trabajo terminado no demuestra que el dato sea correcto: compara con la cuenta manual. Si el trabajo no se creó, revisa el mensaje de PowerShell antes de seguir.

## ¿Cuándo usarlo?

Para consultar aparte una labor puntual. Si necesitas algo diario aun después de cerrar sesión, planifica la hora, la cuenta que lo ejecutará y el registro de salida antes de usar un programador.

## Practica y comprueba

Crea un trabajo que cuente cuatro salas ficticias y redacta en una nota la hora y la acción que necesitaría un informe diario. No programes nada ni cambies el sistema.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: el entorno de revisión no tiene PowerShell 7.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_jobs) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 24,26,45,48,55,57,59,61–65.

[← Anterior](08-lee-respuestas-json-de-prueba.md) · [Siguiente →](10-previsualiza-cambios-y-cuida-credenciales.md)
