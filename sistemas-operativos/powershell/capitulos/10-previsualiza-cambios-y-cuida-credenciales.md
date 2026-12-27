# 10 · Previsualiza cambios y cuida credenciales

Un equipo necesita cambiar el nombre de un archivo de ensayo. Primero verás el efecto sin aplicarlo ni tocar credenciales reales.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Para qué sirve comprobar una ruta? Qué diferencia hay entre acción y previsión? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** WhatIf anuncia acción sin ejecutarla cuando el cmdlet la admite; -NewName indica nuevo nombre; usa únicamente directorio ficticio, nunca claves reales.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de empezar

Abre PowerShell en una carpeta de práctica creada para este ejercicio. Crea allí un archivo llamado `borrador.txt` con tu editor. `Rename-Item` cambia el nombre de un elemento. `-LiteralPath` toma la ruta tal cual; `./` significa la carpeta actual y el punto antes de `txt` separa nombre y extensión. `-NewName` indica solo el nombre de destino y `-WhatIf` pide una simulación. Los guiones introducen parámetros, las comillas simples delimitan texto y los espacios separan argumentos. `Get-ChildItem` muestra los elementos: lo usaremos para comparar antes y después.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Lista el archivo → Simula el cambio → Lista de nuevo](../assets/10-recorrido.svg)

</details>

## ¿Por qué?

Anticipar qué elemento afectará una orden sin modificar el archivo de prueba.

## ¿Para qué?

Para revisar un cambio de nombre en una carpeta desechable antes de considerar su aplicación.

## ¿Cómo?

Lista los archivos, identifica el borrador, simula su nuevo nombre y vuelve a listar. Predice si el archivo cambia antes de leer la segunda lista.

```powershell
Get-ChildItem
Rename-Item -LiteralPath './borrador.txt' -NewName 'informe.txt' -WhatIf
Get-ChildItem
```

Debe verse el aviso de simulación y debe seguir apareciendo `borrador.txt`. Si no existe, revisa la carpeta y el nombre; no quites `-WhatIf` para diagnosticarlo. Para autenticación, un comando compatible puede recibir un objeto de credencial obtenido con `Get-Credential` en vez de una contraseña escrita en el guion; eso no lo convierte en un almacén y no necesitas pedir ni usar una contraseña en esta práctica.

## ¿Cuándo usarlo?

Antes de cambios de archivos, cuando el comando admite simulación; no todos los comandos aceptan el parámetro.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Previsualiza a.txt → b.txt sin renombrar. | Registra aviso de previsualización y demuestra que el archivo conserva su nombre. |
| Intermedio | En carpeta temporal con cita.txt y agenda.txt, simula cita→nota y verifica ambas siguen. | Las listas inicial y final coinciden y el archivo ajeno a la simulación permanece intacto. |
| Difícil | Diseña revisión de dos nombres alternativos para un archivo ficticio; registra lista inicial/final, comando y aviso, explica por qué no usar credenciales en texto. | Las dos previsualizaciones conservan archivos y la nota excluye datos de credenciales. |

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tus resultados](../practicas/10-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. WhatIf anuncia acción sin ejecutarla cuando el cmdlet la admite. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Con una nota ficticia `reunion.txt`, demuestra sin aplicar cambios cómo se llamaría `acta.txt`. Explica dónde guardarías las instrucciones y por qué no incluirías una clave. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se verificaron los ejemplos en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/rename-item) · [Referencia complementaria](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 38, 58, 67–69.

[← Anterior](09-ejecuta-y-revisa-trabajos-de-prueba.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Archivo ficticio mapa.txt: previsualiza copia hacia ficha.txt mediante un nombre nuevo; comprueba que no se escribió.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a WhatIf y protección de datos.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 11](11-comprueba-version-y-comandos-disponibles.md) cuando hayas terminado las prácticas.
