# Pistas progresivas · Linux

[Volver a la guía](README.md) · [Rectifica tu solución](RECTIFICA-TU-SOLUCION-3.0.md)

Intenta cada actividad con su ficha. Abre solamente la pista que necesitas; primero la regla, luego la pregunta, una forma de organizar y finalmente una estructura parcial. Registra el nivel de ayuda.

## Capítulo 01

[Volver al capítulo](capitulos/01-que-es-linux.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El editor es aplicación, no núcleo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué pieza coordina la escritura al disco?

</details>

<details><summary>Pista 3 · organiza</summary>

Coloca editor arriba, núcleo debajo y almacenamiento al final; Ubuntu reúne el conjunto.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Editor → ? → almacenamiento; Ubuntu abarca herramientas y núcleo.

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Las distribuciones pueden compartir familia de núcleo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué necesidad tienen ambos equipos?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara disponibilidad de escritorio y propósito general, no solo la apariencia.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Debian / Ubuntu: uso notas; herramienta/edición y fuente ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Cambiar lo visible no demuestra cambio de núcleo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué información mostraría una pantalla de menú?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa interfaz, distribución y núcleo en tres frases.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Si cambia solo el escritorio, cambia ...; para identificar distribución consulta ...

</details>

## Capítulo 02

[Volver al capítulo](capitulos/02-elige-y-prueba-linux.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

RAM y disco no se sustituyen.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué dos tareas debe conservar el equipo?

</details>

<details><summary>Pista 3 · organiza</summary>

Anota cada recurso en su propia columna; apunta la impresora sin prueba.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

RAM 4 GB; disco 40 GB; tareas ...; límite ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Compara cada requisito con el recurso correspondiente.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál edición exige más memoria que la disponible?

</details>

<details><summary>Pista 3 · organiza</summary>

A pasa umbrales ficticios, B no; compatibilidad sigue pendiente.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

A: 3/20 frente a 4/40; B: 6/25 frente a ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Una VM o USB de prueba no hacen funcionar automáticamente el programa exclusivo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué ocurre si migras y la tarea imprescindible falla?

</details>

<details><summary>Pista 3 · organiza</summary>

Prioriza sistema vigente; prueba solo en entorno compatible y con recursos.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Si aplicación imprescindible no confirmada, decisión ...; posible prueba ...

</details>

## Capítulo 03

[Volver al capítulo](capitulos/03-descarga-y-verifica-la-iso.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

amd64 sirve para x86-64; servidor es edición, no arquitectura.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué ficha cumple ambas necesidades?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa familia del procesador y entorno previsto en columnas.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

amd64 Desktop: arquitectura ... / edición ...; ARM ...; servidor ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Firma válida no asegura que los bytes descargados sean los firmados.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál fila conserva una discrepancia de hash?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara ambos campos y no apruebes si falta alguno.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Fila A: válida/igual → ...; B: válida/distinta → ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Sin firma fiable no sabes si la referencia es auténtica.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué se necesita además de un hash igual?

</details>

<details><summary>Pista 3 · organiza</summary>

Anota nombre, página oficial, verificación de firma y coincidencia antes de arrancar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula-desktop-amd64.iso; fuente ...; firma pendiente; hash ...; decisión ...

</details>

## Capítulo 04

[Volver al capítulo](capitulos/04-instala-linux-en-una-maquina-virtual.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

La ISO aporta datos; no es el destino.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál medio fue creado específicamente para el invitado?

</details>

<details><summary>Pista 3 · organiza</summary>

Dibuja flecha ISO→disco virtual; marca disco físico fuera de operación.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

ISO fuente / 32 GB destino / 512 GB ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Retirar ISO cambia dispositivo de arranque, no conserva por sí mismo una instalación.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué muestra la maqueta si todavía arranca desde instalador?

</details>

<details><summary>Pista 3 · organiza</summary>

Contrasta menú «Probar/Instalar» con escritorio del disco instalado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Antes ISO: ...; después: si disco instalado ...; si no ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Arranque y persistencia son dos pruebas diferentes.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto guardaste como referencia?

</details>

<details><summary>Pista 3 · organiza</summary>

Registra nota antes y después; compara contenido y ubicación, no solo nombre.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Antes: nota aula; después: ruta, texto, observación de arranque ...

</details>

## Capítulo 05

[Volver al capítulo](capitulos/05-identifica-un-dispositivo.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

La interfaz virtual no es la tarjeta física.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué red observa cada equipo?

</details>

<details><summary>Pista 3 · organiza</summary>

Registra dos fuentes de datos, no deduzcas acceso a Internet.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Anfitrión: ...; invitado: Ethernet ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Aparecer en inventario es menos evidencia que funcionar.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué resultado adicional existe en B?

</details>

<details><summary>Pista 3 · organiza</summary>

Haz tabla detectado / prueba / alcance.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

A enumerado/...; B enumerado/archivo recibido ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Primero determina dónde debería verse el dispositivo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿La impresora física está compartida con la VM?

</details>

<details><summary>Pista 3 · organiza</summary>

Consulta información de anfitrión e invitado separadas y limita el informe.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Síntoma: ausente del inventario VM; evidencia pendiente: ...

</details>

## Capítulo 06

[Volver al capítulo](capitulos/06-archivos-y-actualizaciones.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

pwd muestra ubicación de terminal, ls entradas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Desde qué carpeta abriste la terminal?

</details>

<details><summary>Pista 3 · organiza</summary>

Contrasta ruta completa con nombre del archivo.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

pwd esperado /home/alumno/Documentos; ls debe mostrar ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Un mismo nombre no identifica un archivo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué componentes de ruta difieren?

</details>

<details><summary>Pista 3 · organiza</summary>

Escribe rutas completas antes de comparar contenido.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

/home/alumno/Documentos/prueba.txt vs /home/alumno/Descargas/...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Actualizar una app no equivale a migrar el sistema.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué aviso no tiene que ver con nueva versión?

</details>

<details><summary>Pista 3 · organiza</summary>

Clasifica modificación, cambio mayor y fallo de acceso; decide qué posponer.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Editor 1.2 = ...; nueva Ubuntu = ...; conexión = ...

</details>

## Capítulo 07

[Volver al capítulo](capitulos/07-permisos-de-un-archivo.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Los primeros tres bits tras tipo pertenecen al propietario.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué w corresponde al propietario y no al grupo?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice el cambio conservando los otros seis bits.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

rw- / r-- / r-- → r-- / ... / ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Retirar y devolver permiso no requiere tocar contenido.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál estado inicial de la segunda copia?

</details>

<details><summary>Pista 3 · organiza</summary>

Traza inicial, quitado y restaurado; actúa únicamente sobre propia copia si VM autorizada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

rw------- → r-------- → ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Acceder a un archivo requiere atravesar el directorio.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿La cuenta tiene permiso x de carpeta?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa identidad, bits de carpeta y archivo, no uses sudo.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

archivo r-- / carpeta sin x / consulta ...

</details>

## Capítulo 08

[Volver al capítulo](capitulos/08-procesos-y-servicios.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

PID y PPID identifican procesos diferentes.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué número identifica a cada bash?

</details>

<details><summary>Pista 3 · organiza</summary>

Empareja cada PID con su padre; no asumas permanencia.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

410 → padre ...; 512 → padre ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Consulta siempre la misma unidad.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué palabra devuelve is-active en la ficha?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa resumen del detalle de status, no arranques ni reinicies.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula.service: status ...; is-active ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Una unidad puede estar activa y no prestar servicio.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué pregunta responde status y cuál exige prueba funcional?

</details>

<details><summary>Pista 3 · organiza</summary>

Escribe dos filas: estado y resultado del usuario.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Estado → status; servicio entrega datos → prueba de lectura ...

</details>

## Capítulo 09

[Volver al capítulo](capitulos/09-lee-registros.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Orden cronológico no es orden en que te lo cuentan.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál hora es menor: 10:14 o 09:50?

</details>

<details><summary>Pista 3 · organiza</summary>

Ordena hora y unidad sin unir dos servicios.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

09:50 ...; 10:03 ...; 10:14 ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

La selección de unidad limita el diario.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué línea de la ficha pertenece a copia.service?

</details>

<details><summary>Pista 3 · organiza</summary>

Filtra aula y anota hora/mensaje resumido; no publicas diario completo.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula.service: 09:50 ...; 10:14 ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Advertencia anterior no demuestra error actual.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Hay un dato posterior al aviso?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara fechas y pregunta si hay respuesta funcional actual.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Hipótesis: aviso anterior resuelto; alternativa: activo pero falla ...

</details>

## Capítulo 10

[Volver al capítulo](capitulos/10-instala-y-retira-un-paquete.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

La candidata no confirma instalación.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué demuestra /usr/bin/tree en la ficha?

</details>

<details><summary>Pista 3 · organiza</summary>

Compara presencia de ejecutable con paquete candidato.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Ejecutable localizado: ...; candidata: ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

La simulación enumera instalar y retirar.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué cambio ajeno figura?

</details>

<details><summary>Pista 3 · organiza</summary>

Anota dos instalaciones y una retirada, sin confirmar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Instalar ejemplo/libejemplo; retirar ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Un programa ya presente no debe retirarse como si fuera nuevo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué indica command -v y qué propone retirar la simulación?

</details>

<details><summary>Pista 3 · organiza</summary>

En ambos casos conserva salida inicial y razón de parada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

tree presente: ...; retiro ajeno: ...

</details>

## Capítulo 11

[Volver al capítulo](capitulos/11-comprueba-espacio-y-recupera-una-copia.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

El espacio libre no es tamaño de la carpeta.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué medida corresponde a los datos por copiar?

</details>

<details><summary>Pista 3 · organiza</summary>

Anota espacio en destino y tamaño del origen; la necesidad real depende del medio.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

df=10 GB libres; du=2 GB ocupados ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Una restauración necesita destino independiente.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto debe conservar cada nota?

</details>

<details><summary>Pista 3 · organiza</summary>

Dibuja origen→copia→restaurado y comparación con fuente.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula.txt azul; lista.txt verde; carpeta nueva ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Nombre idéntico no significa bytes iguales.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué contenido cambia de azul a rojo?

</details>

<details><summary>Pista 3 · organiza</summary>

Registra nombre, comparación y decisión de no aceptar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula.txt origen azul/restaurado rojo → ...

</details>

## Capítulo 12

[Volver al capítulo](capitulos/12-entiende-la-red-de-tu-maquina-virtual.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Dirección no es ruta.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto comienza por default?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa tres campos y sus fuentes.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Interfaz ...; IPv4 ...; salida ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

ip enumera información observable, no cambia por leerla.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué dato falta en la segunda ficha?

</details>

<details><summary>Pista 3 · organiza</summary>

Consulta interfaz, dirección y ruta dentro de invitado, o usa fichas.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`ip -br address; ip route; default ...`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El invitado puede usar Ethernet virtual aunque anfitrión use Wi-Fi.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Dónde está el enlace físico?

</details>

<details><summary>Pista 3 · organiza</summary>

Dibuja dos cajas y un enlace virtual, separa salida prevista de conexión externa comprobada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Anfitrión Wi-Fi → red física; invitado enp0s3 → enlace virtual ...

</details>

## Capítulo 13

[Volver al capítulo](capitulos/13-gestiona-usuarios-y-permisos-compartidos.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Lectura de hoja y atravesar carpeta son controles separados.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué acceso necesita lector para llegar a hoja?

</details>

<details><summary>Pista 3 · organiza</summary>

Matriz gestor/lector con dos columnas de contenido y ruta.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Gestor archivo r/w carpeta x; lector ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Antes de crear cuentas, comprueba que no son ajenas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué nombre de práctica aparece ocupado?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice acceso de cada rol de la ficha; no actúes si ocupado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

aula-lector ocupado → ...; gestor pendiente ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El fallo puede residir en ruta, no contenido.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál permiso de carpeta falta?

</details>

<details><summary>Pista 3 · organiza</summary>

Confirma identidad/grupo y bits, propone cambio acotado al rol en copia autorizada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Lector sin x; archivo r; comprobar ... antes de ...

</details>

## Capítulo 14

[Volver al capítulo](capitulos/14-configura-y-comprueba-un-servicio-de-laboratorio.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

oneshot puede quedar inactivo tras completar.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿La tarea pretende permanecer escuchando?

</details>

<details><summary>Pista 3 · organiza</summary>

Mide estado, código y mensaje esperado por separado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

inactive + código exitoso + mensaje ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

El diario aporta evidencia de una ejecución concreta.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál unidad pertenece a la tarea ficticia?

</details>

<details><summary>Pista 3 · organiza</summary>

Coteja hora, éxito y mensaje, no cambies unidades.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

`systemctl --user status aula-ensayo.service; journalctl --user -u ...`

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Código distinto de cero es señal de fallo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué dato esperado falta de la segunda ficha?

</details>

<details><summary>Pista 3 · organiza</summary>

Consulta registro y configuración de esa unidad, no reinicia otros servicios.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

exit-code observado; mensaje ausente; decisión ...

</details>

## Capítulo 15

[Volver al capítulo](capitulos/15-programa-y-verifica-un-respaldo-pequeno.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Programar no equivale a ejecutar.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué hora corresponde a recuperación?

</details>

<details><summary>Pista 3 · organiza</summary>

Dibuja tres hitos sin fusionarlos; señal de cada uno.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

09:00 programa; 09:01 ...; 09:03 ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

La presencia de archivo no distingue copia de restauración.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué ruta nueva se pretende comprobar?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa hora de diario, existencia y comparación, o registra que no se ejecutó.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

copia / copia-restaurada / diario y comparación ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El temporizador visible no demuestra que corrió.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué distingue ejecución ausente de ejecución fallida?

</details>

<details><summary>Pista 3 · organiza</summary>

Lee última activación y diario; luego consulta destino._

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Hipótesis A: aún no disparó; B: corrió con error; contrastar ...

</details>

## Capítulo 16

[Volver al capítulo](capitulos/16-opera-y-recupera-tu-laboratorio.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Actividad, copia y recuperación responden preguntas distintas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál evidencia corresponde a bytes de datos?

</details>

<details><summary>Pista 3 · organiza</summary>

Clasifica estado de unidad, copia existente y contenido restaurado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

servicio ...; copia ...; recuperación ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Distingue ausencia simulada de pérdida real.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué cambió entre observaciones?

</details>

<details><summary>Pista 3 · organiza</summary>

Escribe tabla antes/después con fuente preservada y destino nuevo.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Antes: no está restaurado; después: azul; original ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Recuperado rojo contradice referencia azul.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué dato podría explicar diferencia sin destruir nada?

</details>

<details><summary>Pista 3 · organiza</summary>

Documenta archivo, ruta, cuándo se copió y nueva comparación.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Síntoma: rojo en lugar de azul; hipótesis: copia anterior u otro dato; prueba ...

</details>

## Capítulo 17

[Volver al capítulo](capitulos/17-aisla-la-causa-de-un-servicio-local.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Estado, escucha, respuesta y registro son observaciones distintas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál dato podría mostrar problema de carpeta en caso guiado?

</details>

<details><summary>Pista 3 · organiza</summary>

Agrupa cuatro pruebas, no conviertas el diagnóstico en mero estado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

status / escucha / curl / diario → pregunta que resuelve ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

A no escucha donde se espera, B sí responde pero mal.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué consulta distingue esos síntomas antes de editar?

</details>

<details><summary>Pista 3 · organiza</summary>

Coteja dirección de escucha y bytes de respuesta con referencia.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

A: escuchar destino ...; B: respuesta y cmp ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

El caso guiado revela causa, pero otra hipótesis sigue siendo posible antes de leer.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué ocurriría si el proceso arrancó en puerto distinto?

</details>

<details><summary>Pista 3 · organiza</summary>

Predice escucha diferente y descártala si diario muestra fallo de carpeta antes de iniciar.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

hipótesis alternativa / predicción / evidencia de descarte ...

</details>

## Capítulo 18

[Volver al capítulo](capitulos/18-documenta-y-comprueba-la-recuperacion.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Reparar y demostrar persistencia son diferentes.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué muestra el diario anterior?

</details>

<details><summary>Pista 3 · organiza</summary>

Anota causa sustentada, cambio mínimo y respuesta después; deja pendiente segundo arranque.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Antes: ...; después: ...; persistencia ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Un ID de arranque distinto identifica otro arranque, no resultado correcto.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué ID de ejemplo corresponde al segundo arranque?

</details>

<details><summary>Pista 3 · organiza</summary>

Antes y después, registra estado, respuesta y cmp; guarda IDs solo en privado.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

A1 → B2; comprobaciones estado/HTTP/bytes ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

La bitácora necesita el límite de la prueba.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué queda pendiente si no puedes reiniciar?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa causa, cambio, prueba anterior/posterior y nueva prueba no observada.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

Causa ruta ausente; cambio ...; bytes ...; nuevo arranque ...

</details>

## Capítulo 19

[Volver al capítulo](capitulos/19-practicas-faciles-reconoce-y-revisa-tu-entorno.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Selecciona consultas para preguntas distintas.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Cuál herramienta muestra ubicación actual?

</details>

<details><summary>Pista 3 · organiza</summary>

Propón pwd/ls y una lectura de proceso, cada una con blanco distinto.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

pwd → ...; ls → ...; ps → ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Archivo, proceso y espacio no miden lo mismo.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué significa el 15 GB de df?

</details>

<details><summary>Pista 3 · organiza</summary>

Escribe tres filas y evita relacionar el PID con el contenido.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

nota.txt visible/permisos; bash PID230; df 15 GB ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Ausencia de ruta y aviso antiguo no prueban causa global.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué falta para afirmar conectividad?

</details>

<details><summary>Pista 3 · organiza</summary>

Separa interfaz/ruta del momento y unidad del aviso.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

red enp0s3, sin default observada; diario ...; conclusión pendiente ...

</details>

## Capítulo 20

[Volver al capítulo](capitulos/20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md)

### Fácil

<details><summary>Pista 1 · concepto</summary>

Define el acceso esperado antes de probar.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué rol debe tener escritura?

</details>

<details><summary>Pista 3 · organiza</summary>

Matriz con lectura y escritura por cuenta, e incluye paso por carpeta.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

gestor L/E sí; lector L ... E ...

</details>

### Intermedia

<details><summary>Pista 1 · concepto</summary>

Copia registrada y restauración son hitos diferentes.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Qué texto debe contener el resultado?

</details>

<details><summary>Pista 3 · organiza</summary>

Coteja hora del diario y bytes en destino independiente.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

08:00 registro; restaurado ... coincide con ...

</details>

### Difícil

<details><summary>Pista 1 · concepto</summary>

Caso negado se interpreta según rol.

</details>

<details><summary>Pista 2 · pregunta</summary>

¿Quién debería escribir y no puede?

</details>

<details><summary>Pista 3 · organiza</summary>

Añade columna esperado/observado y marca discrepancia, luego conserva evidencia de recuperación.

</details>

<details><summary>Pista 4 · estructura parcial</summary>

gestor esperado sí/observado no = ...; lector esperado no ...

</details>

## Capítulo 21

[Laboratorio, pistas específicas e incidente documental](capitulos/21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md). Las pistas de C están separadas de la preparación del instructor.
