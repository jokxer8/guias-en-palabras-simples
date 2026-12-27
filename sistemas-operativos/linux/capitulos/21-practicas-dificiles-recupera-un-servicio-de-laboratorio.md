# 21 · Prácticas difíciles: recupera un servicio de laboratorio

[Anterior](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

Vuelve a los capítulos [17](17-aisla-la-causa-de-un-servicio-local.md), [18](18-documenta-y-comprueba-la-recuperacion.md) y [20](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md). Sin consultar sus soluciones, responde: ¿qué diferencia hay entre un servicio activo y una respuesta correcta? ¿Qué prueba distingue una copia guardada de otra recuperable? ¿Qué evidencia permite saber si reiniciaste de verdad?

Un aula necesita recuperar su página local. El responsable te informa que el servicio no entrega la página esperada. Tu objetivo es diagnosticar el incidente, realizar el cambio mínimo y demostrar que el sistema y su contenido se recuperan tras iniciar de nuevo la sesión de laboratorio.

### Las piezas que vas a usar

- Un **síntoma** es lo que observas; una **hipótesis** es una explicación que todavía debes comprobar. La **causa** es la explicación apoyada por evidencia.
- El estado del servicio, el diario (registro de sus acciones), el puerto que escucha y la respuesta HTTP son pruebas distintas. Una copia de referencia, guardada fuera del contenido servido, permite comparar los bytes exactos.
- Un servicio de usuario se ejecuta bajo tu cuenta. `systemctl --user` consulta o cambia solo las unidades de ese usuario; `status` muestra estado, `cat` muestra su configuración, `daemon-reload` vuelve a leerla cuando la editas. `journalctl --user -u nombre.service` selecciona sus registros. El guion doble introduce una opción; `-u` recibe el nombre de unidad.
- `curl` solicita una respuesta local; `-f` trata errores HTTP como fallo, `-sS` reduce la salida sin ocultar errores y `-o archivo` guarda la respuesta. `cmp` compara dos archivos: sin diferencias devuelve 0. `cat /proc/sys/kernel/random/boot_id` muestra el identificador del arranque actual, no un contador de sesiones. No publiques identificadores ni registros completos.

![Observa, contrasta hipótesis, corrige una causa y verifica la persistencia](../assets/21-esquema.svg)

## ¿Por qué y para qué?

Un estado «activo» no garantiza una página correcta; una reparación que funciona una vez no demuestra que sobreviva al reinicio. Practicar con una avería conocida ayuda a entender las herramientas. Diagnosticar sin conocer la causa permite comprobar si puedes elegir las herramientas sin seguir instrucciones completas.

## ¿Cómo? De una reparación guiada a tres actividades

### A · Laboratorio guiado: aprende una reparación conocida

En una VM desechable con instantánea, realiza la preparación **A** del documento [Rectifica tu solución](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-rectifica-tu-solucion.md#a--laboratorio-guiado). Este ejemplo **revela intencionalmente la causa**: antes de observar, predice qué pasará si systemd intenta iniciar un servicio desde una carpeta que no existe. Luego comprueba el registro, corrige únicamente esa carpeta y contrasta la respuesta con la referencia.

**Entrega:** predicción, primer mensaje de error, cambio preciso, verificación del servicio y comparación de bytes. Explica qué prueba aporta cada dato. No reutilices este incidente como evidencia de diagnóstico autónomo.

### A2 · Práctica fácil independiente: separa las evidencias

Con una ficha ficticia de tres observaciones —unidad marcada como activa, respuesta HTTP recibida y contenido distinto de una copia de referencia— escribe qué demuestra cada una y qué no. No cambies ningún servicio. Propón una cuarta lectura segura para distinguir disponibilidad y contenido.

**Entrega y aceptación:** ficha con tres evidencias, sus límites y una hipótesis comprobable; no concluye que el servicio es correcto únicamente por estar activo ni presenta una comprobación documental como ejecución real.

### B · Práctica intermedia: decide qué medir

Partiendo del servicio guiado recuperado, conserva la página original y la referencia. Sin cambiar configuraciones, reinicia únicamente la VM e inicia sesión. Comprueba que cambió el identificador de arranque; luego registra estado y respuesta, y compara los bytes. Si no puedes reiniciar, anota persistencia pendiente. Propón otra observación que distinguiría «servicio disponible» de «contenido correcto».

**Entrega:** tabla de observación con resultados de ambos arranques, y una explicación de por qué no basta el estado «activo».

### C · Evaluación independiente: incidente sin causa conocida

La persona instructora prepara una nueva VM de práctica y elige una variante **sin decirte cuál**, siguiendo las indicaciones del archivo de solución. No debes consultar esa preparación ni realizarla tú mismo. Si trabajas solo y no dispones de un laboratorio previamente preparado, puedes practicar A y B; marca C como **pendiente de evaluación independiente**.

**Situación:** el servicio `eps-aula21-eval.service` no entrega la respuesta requerida. Dispones de una copia de referencia en `~/eps-aula21-eval/referencia/index.html` y de archivos ficticios del laboratorio. La dirección prevista es `http://127.0.0.1:8766/`. Debe servir exactamente la referencia después de iniciar la sesión y tras reiniciar la VM.

**Restricciones:** VM Linux descartable propia, con instantánea, systemd de usuario, Python 3 y curl disponibles. Sin red pública, privilegios de administrador, NAS, equipo principal, credenciales reales ni cambios en servicios ajenos. El servidor didáctico `http.server` no se recomienda para producción. Mantén la escucha exclusivamente en 127.0.0.1; no cambies cortafuegos, puerto o permisos para probar al azar.

1. Registra el síntoma sin modificar nada. Anota fecha/hora, unidad y respuesta observada.
2. Formula al menos dos hipótesis distintas y elige una prueba de lectura para cada una. Predice qué observarías si fuera cierta.
3. Contrasta las predicciones con estado, diario, configuración, escucha y archivos según corresponda. Distingue «no pude comprobarlo» de «no existe».
4. Conserva una copia de la configuración **de esta unidad de práctica** sin sobreescribir la referencia. Aplica solo una corrección respaldada por evidencia. Si aparece otro fallo no previsto o falta un requisito, detente y anótalo.
5. Comprueba estado, escucha en la dirección prevista, respuesta HTTP y bytes comparados. Reinicia exclusivamente la VM, inicia sesión y repite; registra el ID de arranque antes y después.
6. Defiende tus decisiones y escribe una recomendación de prevención.

| Observación | Mi predicción | Resultado obtenido | Qué hipótesis confirma o descarta |
|---|---|---|---|
| Estado inicial | | | |
| Registro relevante | | | |
| Escucha local y respuesta | | | |
| Configuración y archivos | | | |
| Después de la corrección | | | |
| Después de reiniciar la VM | | | |

**Entregable:** informe de incidente con síntoma, dos hipótesis, evidencias, copia preservada, cambio exacto y justificación, pruebas antes/después, y limitaciones. No incluyas registros completos, datos personales ni capturas sensibles.

**Criterios de aceptación:** el servicio vuelve a entregar la página correcta solo en la dirección local prevista; la referencia se mantiene intacta; la comparación coincide en ambos arranques; identificación de causa demostrada, sin cambios ajenos al alcance. Si la ejecución está bloqueada, no marques esos criterios como cumplidos.

### Rúbrica de C (100 puntos)

| Criterio | Puntos | Evidencia |
|---|---:|---|
| Comprensión | 15 | Distingue síntoma, causa y evidencia. |
| Planificación | 15 | Dos hipótesis y pruebas elegidas antes de cambiar. |
| Funcionamiento | 25 | Corrección mínima, servicio activo y respuesta idéntica. |
| Errores y límites | 15 | Descarta hipótesis; distingue ausencia de datos de un fallo. |
| Organización | 10 | Copia propia, alcance acotado y referencia intacta. |
| Pruebas | 10 | Escucha, respuesta y comparación antes y después de reiniciar. |
| Documentación | 10 | Cronología, justificación, prevención y límites. |

80 puntos es un umbral orientativo de práctica, no una acreditación profesional. Cumplir el aislamiento y preservar los datos son requisitos esenciales: no se aprueba si se vulneran, aunque el resultado sea correcto. Si faltó el reinicio o la ejecución, la prueba queda parcial.

## ¿Cuándo usarlo y cuándo evitarlo?

Úsalo para aprender a diagnosticar en un entorno desechable. No provoques fallos deliberados en servidores reales ni extrapoles el funcionamiento tras iniciar sesión a una disponibilidad previa a esa sesión.

## Pistas, rectificación y repaso

Intenta C sin leer la preparación. Abre [Pistas](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-pistas.md) una por una solo si te atoras y [Rectifica tu solución](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-rectifica-tu-solucion.md) al terminar. Registra si completaste la evaluación sin ayuda, con una pista conceptual, con varias pistas, consultando la solución o después de repetir el ejercicio.

- **24 horas:** explica qué evidencia distingue proceso, servicio y resultado sin repetir los comandos de memoria.
- **7 días:** pide una variante distinta a quien prepara el laboratorio; formula hipótesis antes de consultar los registros.
- **30 días:** revisa el informe de incidente sin mirar la solución y plantea cómo comprobarías una nueva condición, por ejemplo una página incorrecta con servicio disponible.

Este es el último capítulo del recorrido editorial actual. La evidencia obtenida aquí permite valorar autonomía en un caso acotado; no certifica administración profesional general.

**Validación:** revisión editorial y documental de esta actualización, ejecución de las nuevas variantes y observación de estudiantes pendientes. Los resultados esperados están separados de la evaluación.

**Fuentes:** [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) · [Entorno de ejecución y códigos de salida de systemd](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) · [Servidor de práctica de Python](https://docs.python.org/3/library/http.server.html).
