# 10 · Diagnostica antes de formatear otra vez

[← Catálogo](../../../README.md) · [Índice de PS Vita](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Lo que vas a entender

Si Windows muestra una letra de unidad pero el contenido no abre, ya tienes dos datos distintos. El **síntoma** describe lo que observaste; una **causa posible** es una explicación que todavía debes poner a prueba. Una comprobación reversible te ayuda a separar ambas cosas sin borrar datos.

**Antes de empezar:** Usa el síntoma exacto. Si la nueva ni siquiera monta, empieza por ese caso de la tabla. Consulta: [04](04-almacenamiento.md), [09](09-validacion-final.md).

![Síntoma → Comprobación → Una decisión](../assets/10-solucion-de-problemas.svg)

*Esquema ilustrativo, no es una captura de pantalla.*

- **¿Por qué?** Cambiar varias cosas a la vez hace imposible aislar la causa.
- **¿Para qué?** Cambiar una sola variable para saber dónde falla la migración.
- **¿Cómo?** Elige el síntoma exacto y empieza por una comprobación que no borre datos.
- **¿Cuándo usarlo?** Si alguna comprobación falla o Windows y la Vita discrepan.

| Síntoma | Posible causa | Comprobación | Solución recomendada |
|---|---|---|---|
| Win32 Disk Imager no abre | Fallo durante el inicio | ¿Abre antes de seleccionar imagen o medio? | Cierra aplicaciones que montan unidades y prueba de nuevo. |
| Falla al abrir con Drive activo | Conflicto con una unidad virtual | Sal de Drive y repite una sola vez | Si abre, no reformatees por ese síntoma. |
| Windows ve la nueva, la Vita no | Formato, controlador o adaptador | Prueba si la original todavía funciona | Verifica la ruta del controlador activo antes de preparar otra vez. |
| No aparece VitaDeploy | Se cambió el origen de las aplicaciones | Arranca con la original | Si reaparece, revisa la copia y el montaje. |
| Desaparece VitaShell | Cambio de unidad o copia incompleta | Compara la raíz con el respaldo | Restaura archivos de la copia, no el firmware. |
| YAMT no monta SD2Vita | No está activo o la asignación no coincide | Lee Ajustes con la original | Conserva los valores comprobados; no superpongas controladores. |
| Capacidad incorrecta | Volumen incompleto, lector o medio defectuoso | Compara el disco físico, el volumen y la capacidad nominal | Prueba otro lector. Verifica integridad solo en la nueva respaldada. |
| GPT en el procedimiento Windows de StorageMgr | Esquema de particiones incorrecto | Propiedades del disco → Volúmenes | No conviertas la original. Revisa el capítulo 05 para la nueva. |
| Faltan archivos ocultos | Filtros del Explorador o cliente FTP | Compara con el origen viendo ocultos y protegidos | Completa el respaldo y repite la comparación. |
| Adaptador mal insertado | Contacto físico deficiente | Apaga y vuelve a colocarlo sin forzar | Si falla también con la original, revisa adaptador y ranura. |
| Windows pide formatear el origen | No puede leer el volumen | Cancela, no escribas nada | Usa la Vita con la original y transfiere por FTP si la lee. |
| Error copiando | Lector, espacio insuficiente o error de lectura | Anota el primer archivo y comprueba espacio | Cambia una variable, compara y no borres el origen. |
| El lector pierde la unidad | Lector o puerto inestable | Prueba otro puerto y un medio conocido | Evita escribir hasta que la conexión sea estable. |
| Archivos corruptos tras copiar | Fallo de integridad | Compara huellas entre respaldo y destino | Prueba el medio nuevo antes de copiar otra vez. |
| Solo funciona la original | Preparación o copia de la nueva | Confirma controlador, formato y contenido de raíz | Corrige solo lo que no coincide; conserva la original. |

**Detente** si la original deja de funcionar, no sabes cuál es la unidad o aparecen errores de lectura repetidos. No aceptes un aviso de formato para averiguar qué ocurre.

## Comprueba que lo entendiste

En papel: el lector pierde la conexión y la recupera al mover el cable. Elige una sola comprobación que no escriba en la tarjeta. Explica qué podrías aprender de su resultado y por qué aceptar un aviso de formato no ayudaría a comprobar la conexión.

[← Anterior: 09](09-validacion-final.md) · [Siguiente: 11 →](11-preguntas-frecuentes.md)
