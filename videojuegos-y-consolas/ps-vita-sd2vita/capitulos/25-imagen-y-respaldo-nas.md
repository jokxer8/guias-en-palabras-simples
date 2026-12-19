# 25 · Respalda la microSD en imagen y verifica la copia en el NAS

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Imagina dos respaldos: en uno copias carpetas que puedes abrir; en el otro guardas una **imagen**, un archivo que reproduce el medio leído por la herramienta. Para comparar la imagen antes y después de transferirla usas una **huella SHA-256** calculada con `Get-FileHash` en PowerShell. Si coincide, es evidencia de que las dos copias tienen el mismo contenido; comprobar si una tarjeta restaurada arranca es otra prueba.

**Antes de empezar:** Tarjeta funcional, lector estable, espacio local aproximadamente igual a la capacidad física, y destino privado en el NAS. No necesitas modificar la Vita.

![Leer → Calcular SHA-256 → Comparar](../assets/25-imagen-y-respaldo-nas.svg)

*Esquema ilustrativo, no es una captura.*

**¿Por qué?** Una copia de carpetas no es lo mismo que una imagen entera y un archivo parcial no es un respaldo.

**¿Para qué?** Conservar el estado completo de la tarjeta y comprobar que llegó intacto a un segundo equipo.

**¿Cómo?** Lee la tarjeta, compara SHA-256 y reserva la restauración para otra tarjeta.

**¿Cuándo usarlo?** Al terminar la configuración y antes de cambios importantes.

## En la práctica

> [!WARNING]
> En Win32 Disk Imager, **Read** va de la tarjeta al archivo; **Write** va del archivo a la tarjeta y sobrescribe el destino. Para hacer la copia usa exclusivamente **Read**. Si Windows pide formatear, cancela. Si la herramienta no ofrece una lectura inequívoca de la tarjeta física, no improvises.

1. Apaga de verdad, extrae la microSD y conecta solo esa tarjeta. Confirma la letra y capacidad en Administración de discos. Cierra aplicaciones que usen el lector. Elige un archivo nuevo como `C:\Respaldos\vita-maestra.img`, fuera de OneDrive; no uses la tarjeta como destino. Confirma espacio y un sistema de archivos que admita archivos de más de 4 GB.
2. Selecciona **Read** y espera el mensaje de éxito. Si ves «Error 21: el dispositivo no está listo», no uses la imagen incompleta. El caso reportó un fallo alrededor del 93 %, sin causa confirmada. Antes de reintentar revisa conexión, otro puerto o lector y espacio. Si hay desconexiones repetidas, conserva la tarjeta y evita insistir.
3. Compara el tamaño con el esperado para la lectura completa del dispositivo. Una lectura configurada para limitarse a particiones asignadas no equivale a imagen de toda la tarjeta. Luego calcula SHA-256 en PowerShell:

~~~powershell
Get-FileHash -Algorithm SHA256 -LiteralPath 'C:\Respaldos\vita-maestra.img'
~~~

4. Transfiere al NAS por tu canal privado. Vuelve a calcular el hash sobre la **copia recibida** (por ejemplo abriendo su ruta de red desde PowerShell) y compara ambos. Guarda tamaño, fecha, modelo de tarjeta y versión de herramientas. No publiques la imagen ni las partidas ni rutas internas.
5. Para validar recuperación, usa una **segunda tarjeta** con capacidad efectiva igual o mayor y confirma tres veces el dispositivo antes de restaurar una imagen verificada con **Write**. Retira cualquier otra unidad extraíble, deja la original a salvo y prueba arranque, capacidad y un guardado. Nunca restaures sobre la única tarjeta que funciona. No llames «restaurado» a un hash que coincide: ese hash solo prueba integridad de la copia.

**Fuera de la imagen:** documenta por separado versión, controlador, montajes y ajustes internos de `ur0:`; la imagen de la microSD no contiene todo el estado interno de la consola. En este proyecto la copia maestra de la tarjeta al NAS y su restauración **siguen pendientes**. Fuentes: [Win32 Disk Imager](https://sourceforge.net/p/win32diskimager/wiki/Home/), [Get-FileHash de Microsoft](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.utility/get-filehash).

### Práctica de lectura

La imagen local y la del NAS tienen una huella igual. Todavía no has probado recuperar una tarjeta de repuesto. ¿Qué anotarías como verificado y qué dejarías pendiente? Si una de las huellas no coincide, no uses esa copia para restaurar.

[← Capítulo 24](24-retroflow-biblioteca.md) · [Capítulo 26 →](26-verifica-y-manten.md)
