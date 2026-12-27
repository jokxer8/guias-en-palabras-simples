# Rectificación · Linux

[Volver a la guía](README.md) · [Pistas](PISTAS-3.0.md)

Resuelve antes de abrir la respuesta correspondiente. Las fichas y los resultados previstos son modelos razonados, no pruebas de ejecución ni de aprendizaje. Cada respuesta contiene una comprobación y un error que sería necesario corregir.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-linux.md)

<details><summary>Fácil · resolución razonada</summary>

Editor = aplicación, núcleo = intermediario entre programas y hardware, Ubuntu = distribución que reúne el sistema. La flecha editor→núcleo→disco representa una solicitud simplificada. No confundir la interfaz con todo el sistema.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Ambas permiten usar editores de notas; Ubuntu Desktop ofrece una edición de escritorio integrada y Debian ofrece varias opciones. Documentación oficial de ambas en capítulo. La foto no acredita versión ni compatibilidad concreta.

</details>

<details><summary>Difícil · resolución razonada</summary>

Cambian ventanas, menús y paneles; la distribución puede permanecer y el núcleo coordinar los mismos recursos. Para identificar versión se requiere información del sistema, no una captura. No se instaló ni ejecutó nada.

</details>

**Reintento sin ayuda (24 h):** En una tablet ves una aplicación de notas y un menú distinto. Escribe qué puede observarse y qué datos serían necesarios para afirmar que cambió el núcleo.

## Capítulo 02

[Volver al capítulo](capitulos/02-elige-y-prueba-linux.md)

<details><summary>Fácil · resolución razonada</summary>

Escribir notas y usar impresora; la RAM de 4 GB puede limitar edición y VM y la impresora no está verificada. No sumar 4+40 ni asumir compatibilidad por espacio.

</details>

<details><summary>Intermedia · resolución razonada</summary>

A cumple mínimos simulados; B falla RAM aun con disco suficiente. En caso real consulta fuentes oficiales de cada edición e indica fecha/arquitectura; cumplir mínimos no garantiza impresora.

</details>

<details><summary>Difícil · resolución razonada</summary>

Mantener el sistema habitual hasta comprobar alternativa; VM o sesión de prueba solo si condiciones y autorización lo permiten, sin instalar ni tocar discos. El error sería recomendar migración por escritorio atractivo.

</details>

**Reintento sin ayuda (24 h):** Equipo ficticio con 8 GB RAM, 12 GB libres y requisito A de 4/20: identifica qué umbral falla y qué dato de la impresora falta.

## Capítulo 03

[Volver al capítulo](capitulos/03-descarga-y-verifica-la-iso.md)

<details><summary>Fácil · resolución razonada</summary>

Desktop amd64 corresponde al equipo x86-64 de oficina. ARM no corresponde; servidor amd64 comparte arquitectura pero otro propósito/edición. No concluyas por tamaño de fichero.

</details>

<details><summary>Intermedia · resolución razonada</summary>

A supera ambas comprobaciones del ejemplo; B no debe usarse. Cambiar solo el criterio de firma permitiría aceptar una descarga dañada. Registra procedencia y nombre exacto.

</details>

<details><summary>Difícil · resolución razonada</summary>

Registrar nombre exacto; obtener lista firmada y clave oficial según documentación, verificar firma y huella. Si falta firma o procedencia confiable, no arrancar. No sustituir referencia por otra de origen desconocido.

</details>

**Reintento sin ayuda (24 h):** Una ISO ficticia tiene hash igual pero clave no confirmada. Explica qué condición falta y qué autorización no puedes dar.

## Capítulo 04

[Volver al capítulo](capitulos/04-instala-linux-en-una-maquina-virtual.md)

<details><summary>Fácil · resolución razonada</summary>

Las escrituras de instalación van al disco virtual 32 GB; disco físico del anfitrión no se selecciona. Si el destino no está identificado, cancela. No confundas capacidad con identidad del disco.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Con disco instalado, reinicio sin ISO debe llevar al escritorio del invitado. Si no arranca, evidencia de instalación pendiente; no conectar discos físicos para resolver.

</details>

<details><summary>Difícil · resolución razonada</summary>

Después de iniciar desde disco virtual, abrir nota y verificar «aula» en el mismo directorio. Si no hay VM o permiso, solo maqueta y ejecución pendiente. Un escritorio sin nota no prueba persistencia.

</details>

**Reintento sin ayuda (24 h):** Una VM ficticia arranca sin ISO pero nota vacía. Explica qué prueba pasó y cuál falló.

## Capítulo 05

[Volver al capítulo](capitulos/05-identifica-un-dispositivo.md)

<details><summary>Fácil · resolución razonada</summary>

Wi-Fi pertenece al anfitrión y Ethernet virtual al invitado. La detección dentro de VM no confirma Wi-Fi físico ni periféricos; tampoco conexión externa.

</details>

<details><summary>Intermedia · resolución razonada</summary>

A detectado, funcionalidad sin probar. B detectado y funcional para esa recepción específica, no para todos los escenarios. No convertir «enumerado» en «correcto».

</details>

<details><summary>Difícil · resolución razonada</summary>

Registra que no figura en inventario virtual; puede no estar compartida o detectada en anfitrión. Consultar ficha del anfitrión y configuración autorizada de VM, sin instalar controladores. Si datos no accesibles, pendiente.

</details>

**Reintento sin ayuda (24 h):** Un USB aparece en anfitrión pero no en invitado. Explica qué observación falta antes de afirmar que el dispositivo está dañado.

## Capítulo 06

[Volver al capítulo](capitulos/06-archivos-y-actualizaciones.md)

<details><summary>Fácil · resolución razonada</summary>

En Documentos, pwd termina en Documentos y ls lista prueba.txt. Si aparece /home/alumno, estás en otra carpeta; no crees un archivo nuevo por confusión.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Son dos ubicaciones diferentes. No borres una por homonimia; para confirmar identidad de contenido habría que compararlo. Si no hay VM, el ejemplo es documental.

</details>

<details><summary>Difícil · resolución razonada</summary>

Editor: paquete; nueva Ubuntu: migración con plan y copia; error conexión: investigar acceso sin añadir repositorios. No apruebes migración o fuentes ajenas para corregir aviso.

</details>

**Reintento sin ayuda (24 h):** En /home/alumno hay lista.txt y en Documentos otro con el mismo nombre: qué consulta distingue ambas rutas sin tocar los datos?

## Capítulo 07

[Volver al capítulo](capitulos/07-permisos-de-un-archivo.md)

<details><summary>Fácil · resolución razonada</summary>

De -rw-r--r-- a -r--r--r-- al retirar escritura del propietario. Cambiar todos los permisos no aísla la regla; observa ls -l en la copia.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Inicial -rw-------; modificación -r--------; restauración -rw-------. Conserva bytes y nombre. La lectura documental no acredita chmod ejecutado.

</details>

<details><summary>Difícil · resolución razonada</summary>

La falta de x puede impedir acceso pese a r del archivo; confirma identidad/grupo y permisos de la ruta. No basta ver el archivo solo, ni otorgar permisos globales; si ACL u otro factor no se observó, pendiente.

</details>

**Reintento sin ayuda (24 h):** Carpeta ficticia permite atravesar pero archivo niega lectura: distingue la prueba que hay que revisar de la del caso anterior.

## Capítulo 08

[Volver al capítulo](capitulos/08-procesos-y-servicios.md)

<details><summary>Fácil · resolución razonada</summary>

410 y 512 son procesos distintos; 120 y 300 son identificadores de sus padres. Los PIDs pueden cambiar, así que no uses números de otra sesión.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Ambos muestran activo; status aporta más detalle (running en ficha). No garantiza que la aplicación atienda. Si la consulta no está autorizada, conserva la maqueta.

</details>

<details><summary>Difícil · resolución razonada</summary>

Pregunta 1: ¿está activa la unidad? status/is-active. Pregunta 2: ¿entrega el dato esperado? observar respuesta local autorizada o ficha. No reiniciar para averiguarlo; si no hay respuesta probada, pendiente.

</details>

**Reintento sin ayuda (24 h):** Un proceso tiene PID 900 y unidad activa. Qué falta para comprobar que una página local contiene el texto esperado?

## Capítulo 09

[Volver al capítulo](capitulos/09-lee-registros.md)

<details><summary>Fácil · resolución razonada</summary>

09:50 aula aviso; 10:03 copia terminó; 10:14 aula activo. No atribuir el mensaje de copia al aula ni diagnosticar por proximidad temporal.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Dos entradas de aula y ninguna de copia. Si journalctl no tiene permisos, no elevar ni modificar configuración; marca lectura limitada.

</details>

<details><summary>Difícil · resolución razonada</summary>

El estado activo posterior no confirma resolución; posible recuperación o problema persistente. Probar resultado esperado mediante consulta segura y leer mensaje contemporáneo. No adjudicar causa por aviso aislado.

</details>

**Reintento sin ayuda (24 h):** 11:05 un aviso y 11:30 estado activo: registra dos hipótesis y una consulta que distinguiría estado de resultado.

## Capítulo 10

[Volver al capítulo](capitulos/10-instala-y-retira-un-paquete.md)

<details><summary>Fácil · resolución razonada</summary>

La ruta indica orden localizable; candidata 2.1 es versión que podría seleccionarse. No equivale a versión instalada ni prueba funcionamiento. Con ruta ausente, no concluir paquete por una sola consulta.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Lee advertencias: ejemplo y dependencia previstos, auxiliar-ajeno se retiraría. Detente: no es un plan aceptable sin autorización. No confundas simulación con instalación.

</details>

<details><summary>Difícil · resolución razonada</summary>

No retirar tree preexistente; no aprobar plan con retiradas ajenas. Guarda las salidas como evidencia y revisa alternativa de solo lectura. No informes cambio ejecutado.

</details>

**Reintento sin ayuda (24 h):** Una simulación instala dos paquetes y retira la biblioteca de otra aplicación: explica qué evidencia necesitas antes de autorizarla.

## Capítulo 11

[Volver al capítulo](capitulos/11-comprueba-espacio-y-recupera-una-copia.md)

<details><summary>Fácil · resolución razonada</summary>

10 GB es libre del sistema y 2 GB corresponde al directorio. Para copiar consulta libre del destino (no solo origen) y tamaño previsto. El margen no acredita integridad ni permisos.

</details>

<details><summary>Intermedia · resolución razonada</summary>

En carpeta restaurada ambos archivos deben comparar idénticos; coteja bytes y deja fuente intacta. Si alguno no coincide, no sobrescribir original para arreglar.

</details>

<details><summary>Difícil · resolución razonada</summary>

Coincide nombre, difiere contenido; restauración no confirmada. Mantén original y copia, revisa cuál entrada produjo la discrepancia en otro destino. No declares recuperación válida.

</details>

**Reintento sin ayuda (24 h):** Copia ficticia con dos nombres iguales al original pero una huella distinta: qué demuestra y qué sigue pendiente?

## Capítulo 12

[Volver al capítulo](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md)

<details><summary>Fácil · resolución razonada</summary>

enp0s3; 10.0.2.15/24; default via 10.0.2.2. No confundir dirección del invitado con enlace físico ni acreditar Internet.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Segunda ficha: ruta por defecto ausente de la salida. No afirma que se dañó red ni altera ajustes. Si no dispones de VM, ambas son lectura documental.

</details>

<details><summary>Difícil · resolución razonada</summary>

La topología separa interfaces; la ruta virtual puede pasar por anfitrión según configuración. Falta prueba de conectividad autorizada, no deducir Internet. No diagnosticar por nombres solos.

</details>

**Reintento sin ayuda (24 h):** Una dirección IPv4 aparece pero no hay ruta default: escribe qué se conoce y qué no, sin cambiar DNS.

## Capítulo 13

[Volver al capítulo](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md)

<details><summary>Fácil · resolución razonada</summary>

Gestor lee/escribe y atraviesa; lector lee y atraviesa sin escribir. Eliminar x impide alcanzar archivo aunque r permanezca.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Detente ante nombre ocupado y planea otro laboratorio descartable autorizado. El gestor debería leer/escribir; lector solo leer. No atribuyas una cuenta real al laboratorio.

</details>

<details><summary>Difícil · resolución razonada</summary>

Verifica grupo e identidad y acceso de carpeta; si esos datos confirman la falta, permitir atravesar solo a grupo correspondiente en laboratorio, sin privilegios globales. Prueba lectura y denegación de escritura por separado.

</details>

**Reintento sin ayuda (24 h):** Lector atraviesa directorio y lee hoja, pero logra modificarla. Explica qué criterio de rol incumple y qué evidencia revisar sin ampliar permisos.

## Capítulo 14

[Volver al capítulo](capitulos/14-configura-y-comprueba-un-servicio-de-laboratorio.md)

<details><summary>Fácil · resolución razonada</summary>

Estado inactive puede ser normal; el diario y resultado confirman ejecución de la tarea breve. No equivale a un servicio permanente.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Registra inactive, ejecución exitosa y mensaje «tarea de aula» en la ficha; si VM no disponible, no afirmar ejecución. No abrir puertos.

</details>

<details><summary>Difícil · resolución razonada</summary>

Fallo: exit-code y mensaje ausente. Primero registra evidencia, revisa solo unidad de práctica y revierte ese cambio si no puede ejecutarse. No atribuyas causa sin diario/configuración.

</details>

**Reintento sin ayuda (24 h):** Estado inactive y diario sin entrada reciente: qué evidencia distinguiría tarea finalizada de tarea nunca iniciada?

## Capítulo 15

[Volver al capítulo](capitulos/15-programa-y-verifica-un-respaldo-pequeno.md)

<details><summary>Fácil · resolución razonada</summary>

Programación, ejecución y restauración separadas; diario solo confirma lo registrado, comparación en otro destino confirma recuperación de esa muestra.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Ficha documental: diario 09:01 y archivo presente según maqueta, restaurado en carpeta nueva a 09:03; comparación de bytes necesaria. Una marca del diario no es comprobación de contenido.

</details>

<details><summary>Difícil · resolución razonada</summary>

A: comprobar última activación; B: leer diario de unidad y ruta esperada. También puede haberse escrito en otro destino; no reprogramar hasta discriminar. Si entorno no disponible, marcas pendientes.

</details>

**Reintento sin ayuda (24 h):** Temporizador a 12:00, diario a 12:00 con error y archivo ausente: qué comprobación corresponde a cada etapa?

## Capítulo 16

[Volver al capítulo](capitulos/16-opera-y-recupera-tu-laboratorio.md)

<details><summary>Fácil · resolución razonada</summary>

Unidad activa prueba estado, fichero presente acredita copia en esa ruta, azul en recuperado permite comparar con azul original. No usar una sola evidencia para las tres capacidades.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Antes falta en destino ficticio; después recuperado azul; fuente sigue intacta. Solo documental si no hay VM. No borres original para simular pérdida.

</details>

<details><summary>Difícil · resolución razonada</summary>

Verifica procedencia de copia y compara sus bytes con referencia. Mantén ambos y crea otro destino si repites. Repetir una copia sin saber origen no corrige la causa.

</details>

**Reintento sin ayuda (24 h):** Servicio activo y archivo recuperado de nombre correcto pero texto distinto: prepara una ficha de resultado parcial y comprobaciones pendientes.

## Capítulo 17

[Volver al capítulo](capitulos/17-aisla-la-causa-de-un-servicio-local.md)

<details><summary>Fácil · resolución razonada</summary>

Estado muestra si unidad inició; escucha si atiende dirección prevista; curl si responde; diario ayuda a explicar fallo conocido. La hipótesis de carpeta debe contrastarse con configuración/registro, no inferirse del estado.

</details>

<details><summary>Intermedia · resolución razonada</summary>

A: dirección/puerto incorrectos o sin escucha prevista, revisar configuración y salida de consulta. B: posible carpeta/documento incorrecto, cotejo de respuesta y referencia. No cambiar puerto al azar.

</details>

<details><summary>Difícil · resolución razonada</summary>

Hipótesis alternativa: proceso escucha otro puerto; prueba de escucha y registro. Si diario confirma que no arrancó por WorkingDirectory y no hay proceso, no es evidencia de puerto alternativo. No presentar la hipótesis como causa demostrada.

</details>

**Reintento sin ayuda (24 h):** Ficha nueva: unidad activa, HTTP responde «Hola B» y referencia «Hola A». Formula dos hipótesis y qué consultas documentales las distinguen.

## Capítulo 18

[Volver al capítulo](capitulos/18-documenta-y-comprueba-la-recuperacion.md)

<details><summary>Fácil · resolución razonada</summary>

Diario previo indica ruta inexistente; tras corregir esa ruta, respuesta igual a referencia. Persistencia no confirmada sin nuevo arranque. No implica disponibilidad antes de iniciar sesión.

</details>

<details><summary>Intermedia · resolución razonada</summary>

A1 y B2 distintos según maqueta; después de reiniciar repetir estado, respuesta y bytes. Sin reinicio, estado parcial. No publicar los IDs reales.

</details>

<details><summary>Difícil · resolución razonada</summary>

Documenta causa apoyada en diario, corrección de ruta y coincidencia de bytes una vez. Marca persistencia pendiente si no hubo reinicio. Si alguien afirma recuperado tras reiniciar, pide segunda evidencia.

</details>

**Reintento sin ayuda (24 h):** Tras corregir una carpeta se restablece respuesta, pero mismo ID de arranque. Explica qué conclusión sería prematura y por qué.

## Capítulo 19

[Volver al capítulo](capitulos/19-practicas-faciles-reconoce-y-revisa-tu-entorno.md)

<details><summary>Fácil · resolución razonada</summary>

pwd indica ruta; ls lista el archivo; ps identifica PID/PPID. No afirmar ejecución si solo ficha, ni instalar software para obtener dato.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Archivo: aparece y modo registrado, no bytes completos. Proceso: PID 230 según ficha, no servicio funcional. Espacio: 15 GB libres; no tamaño de nota. Cada evidencia tiene límite.

</details>

<details><summary>Difícil · resolución razonada</summary>

La interfaz está listada, no se observó ruta default; aviso antiguo no prueba estado actual. Pendiente respuesta local/diagnóstico en entorno autorizado. No modificar red.

</details>

**Reintento sin ayuda (24 h):** Ficha con 4 GB libres, archivo modo solo lectura y servicio activo: redacta tres conclusiones acotadas y una afirmación que no se puede hacer.

## Capítulo 20

[Volver al capítulo](capitulos/20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md)

<details><summary>Fácil · resolución razonada</summary>

Gestor L/E sí; lector L sí E no; ambos deben poder atravesar según tarea. No confundir denegación prevista con fallo ni modificar permisos globales.

</details>

<details><summary>Intermedia · resolución razonada</summary>

Diario indica copia completa; restaurado curso coincide con referencia según ficha, pero requiere comparación real si se ejecuta. Original no se toca.

</details>

<details><summary>Difícil · resolución razonada</summary>

Escritura denegada al gestor incumple el rol; al lector es esperado. Revisar identidad, grupo y acceso directorio/archivo en VM. Recuperación de texto es prueba diferente; pendiente en equipos sin entorno. No declarar aprobado por una sola evidencia.

</details>

**Reintento sin ayuda (24 h):** Lector lee y escribe, gestor también; copia verificada. Qué criterio esencial sigue fallando pese a tener recuperación correcta?

## Capítulo 21

[Rectificación específica del laboratorio](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio-rectifica-tu-solucion.md). No abras la variante de instructor antes de resolver. Los expedientes de lectura tienen su propia rectificación separada.
