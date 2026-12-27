# 15 · Programa y verifica un respaldo pequeño

[Anterior](14-configura-y-comprueba-un-servicio-de-laboratorio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](16-opera-y-recupera-tu-laboratorio.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **archivo restaurado y unidad** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Un temporizador solicita ejecución, pero no certifica que ocurrió; `AccuracySec` ajusta ventana, no garantiza exactitud.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No usar reloj del sistema, cuentas reales ni respaldo de producción.

## Antes de seguir

En el capítulo 14 tú iniciabas una tarea. Ahora `systemd-run` prepara una ejecución programada, `journalctl` recupera la hora registrada y `cmp` compara los bytes de lo restaurado. No son tres maneras de medir lo mismo: antes del disparo puedes ver el temporizador en espera sin que exista la copia. Decide qué observación necesitarías para afirmar después «se ejecutó y la copia se puede usar».

Una copia manual te dice que sabes copiar. Una copia programada te permite comprobar que la tarea se ejecutó cuando no la iniciaste manualmente. Aún falta demostrar que puedes recuperar algo de ella.

## ¿Por qué?
Ver un temporizador en espera no significa que ya exista una copia válida. Comprueba por separado la ejecución, el archivo producido y la recuperación.

## ¿Para qué?
Un **temporizador** le indica al gestor de servicios cuándo ejecutar una tarea. Aquí programarás una sola ejecución en una VM, sin servicios del sistema ni permisos administrativos.

## ¿Cómo?

```text
Temporizador → copia el archivo ficticio → deja un registro
                                              ↓
Original ──────── comparación byte a byte ← copia restaurada
```

En tu VM Ubuntu o Debian, abre Bash y ejecuta `systemctl --user list-units --no-pager`. Si falla la conexión con el gestor de usuario, no sigas ni uses `sudo`. Mantén abierta la sesión hasta terminar.

1. Prepara un directorio exclusivo y un archivo ficticio. Usa la misma terminal para conservar las variables. Si algún paso falla, detente.

```bash
laboratorio=$(mktemp -d "$HOME/eps-respaldo-XXXXXXXX") &&
mkdir -- "$laboratorio/copia" "$laboratorio/restaurado" &&
printf '%s\n' 'Inventario de práctica: 3 cuadernos' > "$laboratorio/original.txt" &&
unidad="${laboratorio##*/}"
```

2. Programa la copia a unos 45 segundos. `--timer-property=AccuracySec=1s` estrecha la ventana, pero no garantiza el segundo exacto. `--user` usa tu sesión y `--unit` asigna un nombre identificable. No inicies el servicio a mano: eso anularía la prueba del temporizador.

```bash
systemd-run --user --unit="$unidad" --on-active=45s --timer-property=AccuracySec=1s /usr/bin/cp -v -- "$laboratorio/original.txt" "$laboratorio/copia/original.txt" &&
systemctl --user list-timers --all "$unidad.timer" --no-pager
```

3. Después de la espera, consulta el diario. Restaura solo si existe el archivo en `copia/`; usa la carpeta vacía recién creada.

```bash
journalctl --user-unit="$unidad.service" -n 12 --no-pager
test -s "$laboratorio/copia/original.txt" &&
cp -- "$laboratorio/copia/original.txt" "$laboratorio/restaurado/original.txt" &&
cmp -- "$laboratorio/original.txt" "$laboratorio/restaurado/original.txt" &&
printf '%s\n' 'Restauración idéntica.'
```

Guarda la hora que aparece en el diario. Si no puedes leerlo, anota «hora sin comprobar» y no confundas la hora prevista con la observada. Si quieres cancelar mientras aún está en espera, usa `systemctl --user stop "$unidad.timer"`. La tarea no se instala para correr en cada arranque.

## ¿Cuándo usarlo?
Para aprender a comprobar una copia programada sin tocar tus respaldos reales. No es una política de respaldo: origen y copia están en el mismo disco y la tarea solo se ejecuta una vez.

## Comprueba el resultado
El diario muestra la ejecución y su hora, existe la copia, y `cmp` devuelve cero y permite imprimir «Restauración idéntica». Una carpeta vacía o un temporizador visible no bastan.

## Un paso más
Conserva la carpeta para el capítulo 16. Distingue `copia/` (de donde recuperas) de `restaurado/` (donde verificas), para no sobrescribir los datos de trabajo durante una prueba real.

**Fuentes:** [systemd-run](https://www.freedesktop.org/software/systemd/man/latest/systemd-run.html) y [systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html).

**Verificación editorial:** Probado el 7 de diciembre de 2026 en una VM desechable de Ubuntu 24.04 LTS con systemd 255. La copia no existía antes del disparo. El temporizador de usuario inició la tarea por sí solo aproximadamente 45 segundos después; el diario registró la ejecución y la copia restaurada coincidió byte por byte con el original.

### Mapa de la idea · Respaldo comprobable

Lee el recorrido sin asumir un resultado: Datos de práctica → Copia separada → Restauración aislada → Compara contenido.

~~~mermaid
flowchart LR
 A["Datos de práctica"] --> B["Copia separada"] --> C["Restauración aislada"] --> D["Compara contenido"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Cronología ficticia: 09:00 temporizador previsto; 09:01 diario «copia creada»; 09:03 verificación restaurada en carpeta nueva. Segunda variante: 09:00 temporizador visible, copia esperada ausente.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una línea de tiempo ficticia separa programación, ejecución y restauración. | Línea de tiempo con tres hitos distintos: programa, ejecuta, recupera; identifica la prueba que corresponde a cada uno. |
| Intermedia · transfiere | Con carpeta nueva, comprueba si se produjo una copia y extrae el resultado del diario. | Ficha de ruta nueva, resultado de diario y presencia de archivo; si una prueba falta, consigna el motivo. |
| Difícil · decide | Caso: temporizador aparece, archivo no existe. Formula dos hipótesis y decide qué observar antes de reprogramar. | Dos hipótesis distinguibles para archivo ausente y prueba de lectura para cada una; evita reprogramar a ciegas. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-15) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-15).

**Recuperación activa:**

- **24 horas:** Temporizador a 12:00, diario a 12:00 con error y archivo ausente: qué comprobación corresponde a cada etapa?
- **7 días (repaso individual):** Cronología: temporizador previsto 14:00; diario «copia creada» 14:01, archivo presente; a las 14:03 restaurado coincide con referencia. Separa programación, ejecución y restauración. Qué prueba faltaría al quitar última fila?
- **30 días (repaso individual):** Temporizador para carpeta de prueba visible en espera; al vencer plazo no hay copia. Entrada del día anterior dice «copia creada». Separa dos hipótesis (no ejecutó / ejecutó sin copia), consultas de lectura y criterio de recuperación sin sobrescribir.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-15).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](16-opera-y-recupera-tu-laboratorio.md).
