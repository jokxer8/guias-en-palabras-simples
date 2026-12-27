# 20 · Prácticas intermedias: prepara una carpeta compartida y recupera sus datos

[Anterior](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **grupos, temporizadores y recuperación** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Una copia programada no es prueba de restauración; acceso efectivo depende de cuenta y ruta.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Evaluación acumulativa 07–16; solo VM descartable.

## Antes de seguir

Traza tres columnas: **quién puede entrar**, **qué se guardó** y **qué se recuperó**. Los permisos son reglas de acceso; el temporizador solo programa la tarea; restaurar implica poder leer un contenido recuperado en otro lugar. Decide qué mostrarías en cada columna antes de ir a la VM.

Quieres que otra cuenta lea una entrega del laboratorio, pero no que la modifique. Además necesitas demostrar que puedes recuperarla desde una copia.

## ¿Por qué?

Un directorio abierto de más expone archivos; una copia que nunca abriste puede no servir.

## ¿Para qué?

Separar lectura de escritura, programar una copia y recuperar un archivo en un destino distinto.

## ¿Cómo?

Usa una VM propia con instantánea, dos cuentas desechables y un grupo de práctica ya configurado; no modifiques servicios reales.

![A: Lectura acotada; B: Copia por horario; C: Restauración aparte](../assets/20-esquema.svg)

### 1. Comprueba los dos roles

Con una carpeta de laboratorio y un grupo compartido, deja que la segunda cuenta lea, pero no cree ni modifique archivos.

**Cómo sabes que lo lograste:** El propietario edita; la segunda cuenta puede leer y no escribir.

### 2. Programa una copia

Desde la cuenta propietaria programa una ejecución en unos minutos; haz que guarde el archivo en un directorio privado de práctica.

**Cómo sabes que lo lograste:** Distingue temporizador activo de ejecución confirmada por su registro y su archivo.

### 3. Recupera sin tocar el original

Extrae la copia en un directorio distinto. Compara el contenido con el original y registra coincidencia.

**Cómo sabes que lo lograste:** El archivo restaurado coincide y el original sigue intacto.

## ¿Cuándo usarlo?

Cuando quieras verificar los permisos y la recuperación sin usar datos de producción.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos-pistas.md) si te atoras y [Rectifica tu solución](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

No marques «automático» si solo ejecutaste el servicio a mano. Si la VM no tiene systemd de usuario, prueba la copia manual y marca el temporizador como no ejecutado.

[Referencia técnica oficial](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html).

## Comprueba tu autonomía

**Datos para las actividades:** Ficha: gestor lee/escribe, lector lee y no escribe. Diario a 08:00 «copia completa», restaurado separado inicialmente «curso», referencia «curso». Variante: escritor rechazado aunque debería modificar.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice permisos de ambos roles antes de probarlos. | Matriz de ambos roles con predicción de lectura y escritura, separando ruta y cuenta. |
| Intermedia · transfiere | Compara diario de copia y resultado restaurado en otra carpeta. | Dos observaciones separadas: registro de copia y comparación del recuperado en destino distinto. |
| Difícil · decide | Entrega matriz de roles y evidencia de recuperación, incluyendo caso de entrada negada o prueba pendiente. | Entrega matriz, evidencia de recuperación y estado de denegación o pendiente; conserva original y justifica límites. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-20) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-20).

**Recuperación activa:**

- **24 horas:** Lector lee y escribe, gestor también; copia verificada. Qué criterio esencial sigue fallando pese a tener recuperación correcta?
- **7 días (repaso individual):** Gestor lee/escribe; lector lee y escribe indebidamente. Diario confirma copia 08:30; restaurado contiene «curso» y original «curso». Matriz de rol previsto/observado y dos filas de evidencia de copia/recuperación. Qué requisito queda incumplido?
- **30 días (repaso individual):** Restaurado coincide, pero lector y gestor reciben acceso denegado al escribir (gestor debería escribir). Temporizador visible, diario inaccesible. Separa hipótesis para ambos problemas, dato faltante y comprobación de recuperación sin sustituir originales.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-20).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md).
