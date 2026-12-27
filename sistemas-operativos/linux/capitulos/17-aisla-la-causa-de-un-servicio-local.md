# 17 · Aísla la causa de un servicio local que no responde

[Anterior](16-opera-y-recupera-tu-laboratorio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](18-documenta-y-comprueba-la-recuperacion.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **estado, escucha, respuesta y registro** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`ss` consulta puertos locales, `curl` consulta contenido HTTP; un mensaje de error en el diario es evidencia, no una orden de reparación.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No abrir cortafuegos, no reiniciar antes de observar ni usar producción.

## Antes de seguir

Una dirección local como `127.0.0.1` apunta a la misma VM. Un **puerto** distingue puntos de conexión dentro de ella. `systemctl` indica si arrancó la unidad, `ss` si hay una escucha y `curl` si responde la página; `journalctl` aporta mensajes del arranque. Si `curl` falla, todavía no sabes cuál de las comprobaciones anteriores explica el síntoma.

La página de prueba dejó de abrir. Antes de reiniciar algo o tocar el cortafuegos, averigua si el servicio arrancó, dónde escucha y qué dejó escrito.

## ¿Por qué?
Que no abra una página no explica la causa. Puedes tener un proceso activo sin un puerto abierto, o un puerto abierto con una respuesta que no era la esperada.

## ¿Para qué?
Separa tres preguntas: ¿se ejecuta el servicio?, ¿acepta conexiones locales en el puerto esperado?, ¿responde con el contenido correcto? La **unidad** es el archivo con el que systemd describe cómo iniciar el servicio.

## ¿Cómo?

![PROCESO: ¿Arrancó?; PUERTO: ¿Escucha local?; RESPUESTA: ¿Devuelve texto?; REGISTRO: ¿Qué falló?](../assets/17-esquema.svg)

```text
Estado de la unidad → Escucha en 127.0.0.1 → Respuesta HTTP → Contenido
systemctl             ss                     curl            texto esperado
                 Si algo falla: revisa el registro y la unidad.
```

### Prepara un fallo conocido

Usa solo una máquina virtual (VM) de práctica con systemd, Bash, Python 3, curl y ss. La preparación escribe en tu carpeta personal de la VM. El diagnóstico posterior solo consulta. No uses el NAS ni una máquina con datos reales. Comprueba primero que `ss -ltn 'sport = :18080'` no muestra una escucha y que no existen `~/eps-http-aula` ni `~/.config/systemd/user/eps-guia-http-aula.service`. Si ya existe alguno, usa una VM limpia en lugar de sobrescribirlo.

```bash
mkdir -p "$HOME/.config/systemd/user" &&
mkdir -m 700 "$HOME/eps-http-aula" &&
mkdir "$HOME/eps-http-aula/publico" &&
printf '%s\n' 'Aula Linux: disponible' > "$HOME/eps-http-aula/publico/index.html" &&
( set -C
  cat > "$HOME/.config/systemd/user/eps-guia-http-aula.service" <<'UNIDAD'
[Unit]
Description=Servidor de prueba En palabras simples

[Service]
WorkingDirectory=%h/eps-http-aula/carpeta-equivocada
ExecStart=/usr/bin/python3 -m http.server 18080 --bind 127.0.0.1 --directory publico

[Install]
WantedBy=default.target
UNIDAD
) &&
systemctl --user daemon-reload
```

Si `/usr/bin/python3` no existe, usa otra VM con los prerrequisitos. Ejecuta `systemctl --user start eps-guia-http-aula.service` y espera el fallo de arranque. No habilites el inicio automático todavía.

### Comprueba sin cambiar nada

```bash
systemctl --user status eps-guia-http-aula.service --no-pager
ss -ltn 'sport = :18080'
curl --noproxy '*' --max-time 3 -fsS http://127.0.0.1:18080/
journalctl --user-unit=eps-guia-http-aula.service -b -n 20 --no-pager
systemctl --user cat eps-guia-http-aula.service
```

Lee cada salida por separado. Aquí el puerto no escucha y curl no conecta. Busca en el registro el error relacionado con el directorio de trabajo (`CHDIR`) y confirma que la ruta declarada no existe. Si la VM no ofrece registros de usuario, usa el estado y la unidad; documenta que el registro quedó inaccesible.

## ¿Cuándo usarlo?
Cuando un servicio local se cae, una página no carga o no tienes claro si falló el proceso o la conexión. Nunca abras un puerto externo para verificar una respuesta que debería ser local.

## Comprueba el resultado
Puedes señalar la línea que explica este fallo: la unidad intenta arrancar en una carpeta inexistente. «Curl no conecta» es el síntoma, no la causa. Deja la reparación para el siguiente capítulo.

## Un paso más
No interpretes «activo» como «funciona». Si el puerto responde, confirma también el texto esperado. Si el puerto aparece ocupado por otra aplicación, no cierres esa aplicación para forzar el ejercicio.

**Fuentes:** [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html), [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) y [servidor de Python](https://docs.python.org/es/3/library/http.server.html).

## Comprueba tu autonomía

**Datos para las actividades:** Usa caso guiado del capítulo. Ficha A unidad activa, escucha distinta de 127.0.0.1:18080; ficha B escucha prevista, HTTP responde pero bytes difieren de referencia. No manipules servicio real.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Ordena cuatro observaciones del caso guiado en una tabla de síntoma e hipótesis. | Tabla de cuatro observaciones (estado, escucha, respuesta, registros) con una hipótesis por comprobar, sin confundir dato y causa. |
| Intermedia · transfiere | Compara un servicio activo que no escucha en la dirección esperada y otro que entrega contenido incorrecto, usando solo lecturas. | Contrasta dos escenarios y nombra una consulta de solo lectura que diferencia respuesta y escucha. |
| Difícil · decide | En el caso guiado, redacta una alternativa plausible antes de leer registros y explica qué la descartaría. | Otra hipótesis plausible con su predicción y evidencia de descarte; marca el caso guiado y no lo presenta como diagnóstico independiente. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-17) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-17).

**Recuperación activa:**

- **24 horas:** Ficha nueva: unidad activa, HTTP responde «Hola B» y referencia «Hola A». Formula dos hipótesis y qué consultas documentales las distinguen.
- **7 días (repaso individual):** A: active, ss escucha 127.0.0.1:18080, curl devuelve «Versión antigua». B: active, ss escucha solo 18081 y curl al 18080 no conecta. Requisito: «Versión nueva» en 18080. Clasifica fallo de cada caso y qué lectura adicional pedirías.
- **30 días (repaso individual):** Unidad Failed, no escucha local, curl no conecta, diario «CHDIR» para carpeta declarada inexistente. Una persona cambia primero el puerto. Justifica por qué no corresponde todavía y qué dato consultarías para confirmar hipótesis. No abras puerto ni reinicies.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-17).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](18-documenta-y-comprueba-la-recuperacion.md).
