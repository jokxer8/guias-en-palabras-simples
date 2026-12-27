# Rectificación de repasos individuales · Linux

Consulta después de intentar cada caso. Son modelos de razonamiento sobre fichas ficticias, no pruebas de una VM ni observación de estudiantes. Los repasos de módulo se conservan aparte y corresponden al tramo ya terminado.

## Repaso 01

<a id="repaso-01"></a>

[Volver al capítulo 01](capitulos/01-que-es-linux.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

A y B comparten núcleo de la familia Linux, pero distribuciones y escritorios pueden diferir. «Notas» es una aplicación. Núcleo igual no confirma bibliotecas, formato ni compatibilidad.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Android tiene núcleo Linux y plataforma de aplicaciones diferente. Para afirmar compatibilidad necesitarías documentación o prueba autorizada de esa aplicación en esos entornos.

</details>

## Repaso 03

<a id="repaso-03"></a>

[Volver al capítulo 03](capitulos/03-descarga-y-verifica-la-iso.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

A es compatible y reúne las comprobaciones; B tiene otra arquitectura; C no es escritorio y no autentica referencia. Huella igual no reemplaza compatibilidad.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Autenticar la lista de huellas con clave oficial comprobada y calcular huella de la ISO exacta, no de la lista; registrar nombre, origen, firma y comparación. No arrancar mientras falte algo.

</details>

## Repaso 05

<a id="repaso-05"></a>

[Volver al capítulo 05](capitulos/05-identifica-un-dispositivo.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Red disponible acredita invitado, no Wi-Fi físico. Ethernet enumerada y funcionando; impresora detectada en anfitrión, sin evidencia funcional ni de que deba verse en invitado.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

PCI anuncia controlador en uso; USB enumera identificadores, no confirma controlador. Ninguna acredita necesidad de firmware. Registrar entorno/dispositivo y consultar documentación o estado antes de instalar; no tocar hardware.

</details>

## Repaso 07

<a id="repaso-07"></a>

[Volver al capítulo 07](capitulos/07-permisos-de-un-archivo.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Quitar u-w deja -r--r----- y u+w recupera -rw-r-----. Solo cambia w del propietario; revisar ls -l y test -w desde cuenta de práctica normal.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

La lectura del archivo puede ser correcta, pero falta atravesar directorio. Cotejar permisos de ruta e identidad; no otorgar acceso global ni modificar archivo a ciegas.

</details>

## Repaso 08

<a id="repaso-08"></a>

[Volver al capítulo 08](capitulos/08-procesos-y-servicios.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

ps con el PID elegido identifica instancia; systemctl status e is-active muestran unidad. PID 500 es proceso principal de esa unidad; no es PID de terminal.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Instalar no implica ejecución; un proceso independiente no prueba que la unidad esté activa. Consultar unidad y relación real con proceso; no reiniciar sin causa.

</details>

## Repaso 09

<a id="repaso-09"></a>

[Volver al capítulo 09](capitulos/09-lee-registros.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

A registra eventos históricos; active indica estado actual. Para B el diario no está verificado. Filtrar con journalctl -b -u unidad y -n 5; anotar acceso denegado.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Filtrar diario del arranque y unidad actuales, leer estado ahora. Ausencia de aviso no demuestra ausencia de fallo. Resumir hora, unidad ficticia y mensaje sin detalles privados.

</details>

## Repaso 11

<a id="repaso-11"></a>

[Volver al capítulo 11](capitulos/11-comprueba-espacio-y-recupera-una-copia.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

df indica espacio libre, du estima ocupación. Nombre presente no prueba datos idénticos; huella distinta deja recuperación no verificada.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Extraer en destino nuevo; comparar cada original/restaurado con cmp o huellas, registrar por archivo. No certificar toda copia por una coincidencia ni proteger de pérdida del mismo disco.

</details>

## Repaso 13

<a id="repaso-13"></a>

[Volver al capítulo 13](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Lector incumple rol al escribir: revisar identidad, pertenencia y bits de grupo/propietario y directorio, sin corregir globalmente.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Detenerse por nombres ocupados; usar VM limpia o datos nuevos autorizados. Consultar identidad, permisos de paso y lectura; no suponer que el archivo sea causa.

</details>

## Repaso 14

<a id="repaso-14"></a>

[Volver al capítulo 14](capitulos/14-configura-y-comprueba-un-servicio-de-laboratorio.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

A termina con éxito y registro; B no equivale a A pese a inactive. Sin diario, el mensaje no está verificado.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Releer con daemon-reload de usuario y comprobar definición concreta; ejecutar solo la unidad de prueba, contrastar Result y mensaje/fecha. No tocar servicio ajeno.

</details>

## Repaso 15

<a id="repaso-15"></a>

[Volver al capítulo 15](capitulos/15-programa-y-verifica-un-respaldo-pequeno.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Programación, diario + archivo y comparación acreditan fenómenos distintos; quitar comparación deja restauración pendiente.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Contrastar horario con diario pertinente y archivo actual, no entrada anterior. Revisar resultado/ruta; restaurar en carpeta nueva, cotejar bytes.

</details>

## Repaso 17

<a id="repaso-17"></a>

[Volver al capítulo 17](capitulos/17-aisla-la-causa-de-un-servicio-local.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

A tiene escucha y respuesta pero contenido no esperado; B no escucha puerto previsto. Revisar ruta/documento o definición y registro, no solo estado.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

CHDIR indica fallo al iniciar en directorio; confirmar ruta declarada y existencia en caso aislado. Cambiar puerto no aborda evidencia; documentar causa y no tocar cortafuegos.

</details>

## Repaso 18

<a id="repaso-18"></a>

[Volver al capítulo 18](capitulos/18-documenta-y-comprueba-la-recuperacion.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Primera parte confirma restauración misma sesión; segunda indica nuevo arranque y respuesta tras sesión. No acredita inicio antes de sesión.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Registrar antes/después, cambio, respuesta y estado; persistencia pendiente por falta de nuevo arranque. Solo en VM autorizada comparar IDs y respuesta tras sesión.

</details>

## Repaso 19

<a id="repaso-19"></a>

[Volver al capítulo 19](capitulos/19-practicas-faciles-reconoce-y-revisa-tu-entorno.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Distribución/entorno, bits de archivo, proceso y capacidad son observaciones distintas. Falta consulta ip; no afirmar red funcional.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

df no informa red ni un evento antiguo. Consultar interfaz, ruta y prueba de destino permitido según capítulo 12; dejar límite de conectividad si falta evidencia.

</details>

## Repaso 20

<a id="repaso-20"></a>

[Volver al capítulo 20](capitulos/20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md)

<details>
<summary>Rectifica el repaso de 7 días</summary>

Lector escribe incumple restricción aun con copia y recuperación comprobadas. Revisar rol e identidad; caso no completo.

</details>

<details>
<summary>Rectifica el repaso de 30 días</summary>

Gestor denegado incumple rol: revisar cuenta, grupo, paso y escritura. Temporizador no acredita ejecución; diario pendiente. Comparación del restaurado acredita ese archivo solamente; conservar original.

</details>
