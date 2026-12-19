# 17 · Aísla la causa de un servicio local que no responde

[Anterior](16-opera-y-recupera-tu-laboratorio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](18-documenta-y-comprueba-la-recuperacion.md)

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
