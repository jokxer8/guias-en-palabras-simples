# 11 · Comprueba versión y comandos disponibles

Un compañero recibe tu guion y aparece «comando no reconocido». Antes de instalar algo o cambiar el equipo, comparen qué consola y comandos tienen.

## Antes de empezar

Escribe en la terminal PowerShell, no en un archivo de texto. `$` identifica una variable; `$PSVersionTable` es la tabla incluida por PowerShell que guarda datos de la sesión. El punto selecciona un dato de la tabla: `PSVersion` es la versión. `Get-Command` consulta qué comandos están disponibles. A continuación va el nombre buscado, sin ejecutarlo; `-ErrorAction` determina cómo tratar errores de esta consulta y `SilentlyContinue` evita mostrar el error de búsqueda en pantalla, sin instalar nada.

![Anota la versión → Busca el comando → Interpreta la ficha](../assets/11-recorrido.svg)

## ¿Por qué?

Distinguir un comando ausente en la sesión de un problema al ejecutar el guion.

## ¿Para qué?

Para documentar, con una comprobación de solo lectura, el entorno donde quieres repetir un ejemplo.

## ¿Cómo?

Primero anota la versión. Después busca un comando que conoces y un nombre inventado. Predice cuál devolverá una ficha con información.

```powershell
$PSVersionTable.PSVersion
Get-Command Get-ChildItem -ErrorAction SilentlyContinue
Get-Command ComandoInventadoParaPracticar -ErrorAction SilentlyContinue
```

La ficha de `Get-ChildItem` indica que esa sesión lo encuentra; el nombre inventado no devuelve ficha. Si falta uno real, consulta su módulo, plataforma y versión admitida. Windows PowerShell 5.1 y PowerShell 7 son ediciones que pueden coexistir; una integración con correo, servicios remotos o un portal necesita requisitos y permisos propios y queda fuera de este ejercicio.

## ¿Cuándo usarlo?

Al compartir guiones entre equipos o al documentar si un ejemplo funciona en diferentes ediciones.

## Practica y comprueba

Escribe una ficha para alguien que va a usar `Get-Date` y una herramienta hipotética de informes llamada `Get-InformeLocal`; comprueba ambos nombres sin ejecutarlos. Anota el resultado esperado antes de empezar y compáralo con lo que obtengas.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: no se verificaron los ejemplos en PowerShell.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/get-command) · [Referencia complementaria](https://learn.microsoft.com/en-us/powershell/scripting/whats-new/differences-from-windows-powershell) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 23, 49–52, 60, 70–72.

[← Anterior](10-previsualiza-cambios-y-cuida-credenciales.md) · [Siguiente →](12-practica-facil-inventaria-archivos.md)
