# 19 · Prácticas fáciles: reconoce y revisa tu entorno

[Anterior](18-documenta-y-comprueba-la-recuperacion.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **distribución, permisos y registros** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Consulta es observación; el resultado sin permisos no implica ausencia.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Evaluación acumulativa 01–18; registra las pistas usadas.

## Antes de seguir

Piensa en una ficha con tres espacios para cada consulta: **pregunta**, **resultado** y **límite**. Por ejemplo, si no puedes leer el diario, sabes que la consulta no produjo evidencia; no sabes aún si hubo fallos. Usa esa distinción para elegir herramientas conocidas sin mirar las soluciones.

Te prestan una máquina virtual de práctica. Antes de instalar o tocar algo, necesitas describir qué hay y separar las observaciones de las conclusiones.

## ¿Por qué?

Un archivo ausente o una consulta sin permisos no significa que el sistema esté roto.

## ¿Para qué?

Identificar la distribución, los permisos, el espacio, los procesos, la red y la disponibilidad de registros.

## ¿Cómo?

En una VM propia, usa consultas de lectura y registra qué viste y qué no pudiste ver.

![A: Identifica; B: Observa; C: Anota límites](../assets/19-esquema.svg)

### 1. Identifica el entorno

Anota nombre de la distribución, usuario y si dos herramientas (`bash`, `ip`) están disponibles.

**Cómo sabes que lo lograste:** Distingue distribución de versión del núcleo y comando ausente de paquete no instalado.

### 2. Compara archivo, proceso y espacio

Crea un archivo propio en una carpeta temporal. Anota su permiso, un proceso visible de la sesión y el espacio libre del sistema de archivos que lo contiene.

**Cómo sabes que lo lograste:** Tres observaciones separadas: permisos, proceso y capacidad.

### 3. Lee red y registros sin cambiarlos

Lista interfaces y trata de leer tres entradas de tu registro de usuario si el entorno lo permite. No compartas direcciones ni registros completos.

**Cómo sabes que lo lograste:** Si no hay herramientas, permisos o entradas, lo anotas sin declarar un fallo.

## ¿Cuándo usarlo?

Al empezar un laboratorio o cuando otra persona necesita repetir un diagnóstico.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](19-practicas-faciles-reconoce-y-revisa-tu-entorno-pistas.md) si te atoras y [Rectifica tu solución](19-practicas-faciles-reconoce-y-revisa-tu-entorno-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Una instantánea es un registro del estado de la VM; este recorrido no necesita cambios persistentes.

[Referencia técnica oficial](https://www.freedesktop.org/software/systemd/man/latest/os-release.html).

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta: Ubuntu invitado; archivo nota.txt visible con modo -rw-r--r--; bash PID 230; df 15 GB libres; interfaz enp0s3 y sin ruta default; diario aviso antiguo.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Elige tres consultas de identificación sin modificar. | Tres consultas seleccionadas con motivo y registro de dato observado o ausencia de acceso. |
| Intermedia · transfiere | Compara archivo, proceso y espacio de la VM, con una fila por observación. | Comparación de archivo, proceso y espacio en tres filas; cada una identifica herramienta y límite. |
| Difícil · decide | Entrega ficha del estado de red y registros, con al menos una conclusión que aún no puedas hacer. | Ficha de red y registros que incluye una conclusión explícitamente no sustentada y la prueba que faltaría. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-19) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-19).

**Recuperación activa:**

- **24 horas:** Ficha con 4 GB libres, archivo modo solo lectura y servicio activo: redacta tres conclusiones acotadas y una afirmación que no se puede hacer.
- **7 días (repaso individual):** Inventario: Debian invitado, nota.txt modo -r--r-----, terminal PID 411, df 12 GB libres y no se pudo consultar ip. Haz ficha de cuatro observaciones e indica qué dato falta para comprobar red.
- **30 días (repaso individual):** Una persona afirma «Linux funciona y tiene red» porque ve 12 GB libres y una entrada antigua del diario; no hay consulta de interfaz ni ruta por defecto. Identifica observaciones para comprobar configuración y alcance real, sin cambiar sistema.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-19).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.

**Cierre del tramo:** reúne la ficha de este capítulo con las de los capítulos anteriores. Cambia los datos ficticios y explica qué conocimientos necesitas combinar. Conserva evidencia y un límite de verificación para cada comprobación; no avances por cantidad de páginas leídas.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md).
