# 10 · Previsualiza cambios y cuida credenciales

Un equipo necesita cambiar el nombre de un archivo de ensayo. Primero verás el efecto sin aplicarlo ni tocar credenciales reales.

## Antes de empezar

Abre PowerShell en una carpeta de práctica creada para este ejercicio. Crea allí un archivo llamado `borrador.txt` con tu editor. `Rename-Item` cambia el nombre de un elemento. `-LiteralPath` toma la ruta tal cual; `./` significa la carpeta actual y el punto antes de `txt` separa nombre y extensión. `-NewName` indica solo el nombre de destino y `-WhatIf` pide una simulación. Los guiones introducen parámetros, las comillas simples delimitan texto y los espacios separan argumentos. `Get-ChildItem` muestra los elementos: lo usaremos para comparar antes y después.

![Lista el archivo → Simula el cambio → Lista de nuevo](../assets/10-recorrido.svg)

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

## Practica y comprueba

Con una nota ficticia `reunion.txt`, demuestra sin aplicar cambios cómo se llamaría `acta.txt`. Explica dónde guardarías las instrucciones y por qué no incluirías una clave. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se verificaron los ejemplos en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/rename-item) · [Referencia complementaria](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 38, 58, 67–69.

[← Anterior](09-ejecuta-y-revisa-trabajos-de-prueba.md) · [Siguiente →](11-comprueba-version-y-comandos-disponibles.md)
