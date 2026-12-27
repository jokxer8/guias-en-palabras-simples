# 14 · Configura y comprueba un servicio de laboratorio

[Anterior](13-gestiona-usuarios-y-permisos-compartidos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](15-programa-y-verifica-un-respaldo-pequeno.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **proceso, unidad y diario** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`Type=oneshot` termina tras ejecutar; `ExecStart` nombra la orden; `daemon-reload` vuelve a leer la definición.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No editar unidad ajena ni levantar un servidor externo.

## Antes de seguir

Recupera la distinción del capítulo 08: una **unidad** dice a systemd qué ejecutar, y el **registro** conserva lo que pasó. `ExecStart` apunta a una orden que escribe una frase y termina; `daemon-reload` hace que el gestor lea la nueva definición. Si una tarea termina sin error, predice qué deberías buscar además de `ActiveState` para comprobarla.

Quieres comprobar que Linux puede ejecutar una tarea definida sin dejar ningún servidor abierto en la red.

## ¿Por qué?

Una tarea iniciada por el gestor de servicios deja un resultado que puedes consultar aunque ya haya terminado.

## ¿Para qué?

Una unidad de systemd describe qué se ejecuta. Con `Type=oneshot`, el trabajo termina y no necesita quedarse activo.

## ¿Cómo?

```text
Unidad de usuario → imprime «Prueba completada» → termina → queda el registro. Sin puertos.
```

En una VM Debian o Ubuntu con sesión gráfica o de terminal y `systemd --user` disponible, comprueba primero `systemctl --user list-units --no-pager`. Si devuelve un error de conexión, no cambies servicios del sistema para continuar. No uses `sudo`.

```bash
mkdir -p ~/.config/systemd/user
(
  set -C
  cat > ~/.config/systemd/user/eps-saludo-practica.service <<'EOF'
[Unit]
Description=Saludo temporal de práctica

[Service]
Type=oneshot
ExecStart=/usr/bin/printf 'Prueba completada\n'
EOF
) && systemctl --user daemon-reload && systemctl --user start eps-saludo-practica.service
```

Si indica que el archivo ya existe, no lo uses ni lo borres. Si tu unidad se creó e inició correctamente:

```bash
systemctl --user show eps-saludo-practica.service -p Result -p ActiveState
journalctl --user-unit=eps-saludo-practica.service -n 10 --no-pager
```

Para revertir solo el archivo que creaste, retíralo y recarga el gestor:

```bash
rm -- ~/.config/systemd/user/eps-saludo-practica.service
systemctl --user daemon-reload
```

## ¿Cuándo usarlo?

Cuando quieres ensayar inicio, registro y retirada de una tarea local corta.

## Comprueba el resultado

El resultado dice `success`, el estado habitual al terminar es `inactive` y el registro muestra `Prueba completada`. Si no hay acceso al diario, anótalo como no comprobado.

## Un paso más

`inactive` no significa fallo en una tarea de una sola ejecución. Comprueba `Result` y el registro antes de empezar a cambiar configuraciones.

**Referencia:** [documentación oficial](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html).

**Verificación editorial:** bloques revisados; práctica completa pendiente de reproducir en una máquina virtual.

### Mapa de la idea · Servicio aislado

Lee el recorrido sin asumir un resultado: Unidad de laboratorio → Estado observado → Registro de servicio → Comprobación local.

~~~mermaid
flowchart LR
 A["Unidad de laboratorio"] --> B["Estado observado"] --> C["Registro de servicio"] --> D["Comprobación local"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Ficha aula-ensayo.service Type=oneshot, finalizada con éxito y estado inactive; diario «tarea de aula». Segunda ficha: exit-code distinto de cero y sin mensaje esperado. No abrir puertos.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice el estado al terminar una tarea de una sola ejecución y qué más revisar. | Predicción justificada de estado y señal complementaria para evaluar ejecución de tarea breve. |
| Intermedia · transfiere | En una VM preparada, compara estado y diario de la tarea ficticia sin abrir puertos. | Registro de estado y mensaje del diario dentro de VM, o ausencia de entorno anotada; sin puertos abiertos. |
| Difícil · decide | Diseña una evidencia de fallo de la tarea y una decisión de reversión si la unidad no se ejecutó. | Describe una señal de fallo, una consulta para corroborarla y el criterio para revertir exclusivamente la unidad de práctica. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-14) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-14).

**Recuperación activa:**

- **24 horas:** Estado inactive y diario sin entrada reciente: qué evidencia distinguiría tarea finalizada de tarea nunca iniciada?
- **7 días (repaso individual):** Unidad de usuario A Type=oneshot: inactive, Result=success, diario «tarea registrada». B: inactive, Result=exit-code, sin mensaje esperado. Completa tabla estado, resultado, registro y conclusión; qué falta si no puedes leer diario?
- **30 días (repaso individual):** Después de editar ExecStart de una unidad de práctica, el gestor conserva definición anterior. Diario muestra texto antiguo y Result=success. Qué harías en una VM descartable para probar nueva definición y mensaje sin afectar otras unidades?

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-14).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](15-programa-y-verifica-un-respaldo-pequeno.md).
