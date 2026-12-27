# 13 · Gestiona usuarios y permisos compartidos

[Anterior](12-entiende-la-red-de-tu-maquina-virtual.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](14-configura-y-comprueba-un-servicio-de-laboratorio.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **permisos de archivo y copia** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

En directorio `x` permite atravesarlo; grupo y propietario son roles; `getent` consulta registros y los nombres reservados no deben reutilizarse.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo VM desechable, no cuentas reales; si nombres existen, detenerse.

## Antes de seguir

El capítulo 07 separaba lectura de escritura. Ahora imagina una puerta y una hoja: el permiso de paso permite llegar a la hoja; el de lectura permite ver su contenido. `getent` confirma si los nombres de práctica están libres, `chgrp` asigna el grupo y `chmod` fija los permisos. Antes de ejecutar, predice qué pasaría si la cuenta pudiera leer la hoja pero no atravesar la carpeta.

Una persona debe consultar un informe, pero no debería cambiarlo ni abrirlo desde cualquier cuenta.

## ¿Por qué?

Compartir con todo el sistema o dar acceso administrativo son soluciones más amplias de lo necesario.

## ¿Para qué?

Un grupo reúne cuentas que necesitan el mismo acceso. En una carpeta, el permiso de ejecución permite atravesarla; en un archivo de texto basta lectura para consultarlo.

## ¿Cómo?

```text
Cuenta lectora → grupo informes → puede abrir. Otras cuentas → no pueden entrar.
```

Hazlo solo en una **VM Debian o Ubuntu desechable**, con instantánea y acceso `sudo`. Si alguno de los dos primeros comandos muestra un registro, detente: esos nombres ya existen. No uses cuentas de personas reales.

```bash
getent passwd epslectora
getent group epsinformes
```

Si ambos están libres:

```bash
sudo groupadd epsinformes
sudo useradd -M -s /usr/sbin/nologin -G epsinformes epslectora
laboratorio=$(mktemp -d)
printf 'Informe de ejemplo\n' > "$laboratorio/informe.txt"
sudo chgrp epsinformes "$laboratorio" "$laboratorio/informe.txt"
chmod 0750 "$laboratorio"
chmod 0640 "$laboratorio/informe.txt"
sudo -u epslectora -- cat "$laboratorio/informe.txt"
sudo -u epslectora -- test -w "$laboratorio/informe.txt"
printf 'Estado de la prueba de escritura: %s\n' "$?"
sudo -u nobody -- cat "$laboratorio/informe.txt"
```

Al terminar, restaura la instantánea para retirar las cuentas y archivos de laboratorio.

## ¿Cuándo usarlo?

Cuando una cuenta de lectura necesita acceso a una carpeta concreta.

## Comprueba el resultado

La lectora obtiene el texto; la prueba de escritura devuelve `1` (no puede escribir); `nobody` recibe permiso denegado. Si estas salidas difieren, registra lo que pasó, no amplíes permisos.

## Un paso más

Un archivo `0640` puede seguir inaccesible si falta permiso de paso en una carpeta del recorrido. Comprueba la ruta antes de cambiar modos.

**Referencia:** [documentación oficial](https://manpages.debian.org/bookworm/passwd/groupadd.8.en.html).

**Verificación editorial:** bloques revisados; práctica completa pendiente de reproducir en una máquina virtual.

### Mapa de la idea · Permisos en laboratorio

Lee el recorrido sin asumir un resultado: Identidad y grupo → Carpeta de prueba → Permisos efectivos → Comprobación por usuario.

~~~mermaid
flowchart LR
 A["Identidad y grupo"] --> B["Carpeta de prueba"] --> C["Permisos efectivos"] --> D["Comprobación por usuario"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Ficha inventada: rol gestor puede r/w de hoja y x de carpeta; lector r de hoja, x de carpeta, no w. Caso alternativo lector sin x de carpeta. Nombres de prueba aula-lector y aula-gestor; estado de disponibilidad: lector ocupado.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una matriz ficticia, separa lectura de hoja y paso a carpeta. | Matriz de permisos por rol que diferencia atravesar directorio de leer su contenido. |
| Intermedia · transfiere | Antes de preparar roles de laboratorio, verifica nombres libres y predice pruebas de ambos roles. | Registro de disponibilidad de los nombres de práctica, predicción del acceso de cada cuenta y condición de parada. |
| Difícil · decide | Una cuenta lectora no puede atravesar la carpeta: explica el diagnóstico y el cambio mínimo permitido sin otorgar privilegios generales. | Diagnóstico con identidad, grupo, permiso de directorio y prueba mínima prevista; evita permisos globales y cuentas reales. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-13) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-13).

**Recuperación activa:**

- **24 horas:** Lector atraviesa directorio y lee hoja, pero logra modificarla. Explica qué criterio de rol incumple y qué evidencia revisar sin ampliar permisos.
- **7 días (repaso individual):** Matriz ficticia: gestor r/w de hoja y x carpeta; lector r hoja y x carpeta; tercero sin acceso. Lector atraviesa y lee, pero además escribe. Separa predicción y observado por rol y elige qué verificación es prioritaria.
- **30 días (repaso individual):** Los dos nombres ficticios de cuentas ya existen según getent. Un lector de esa instalación no abre una hoja aunque tiene r en archivo. Explica condición de parada al preparar cuentas y plantea una hipótesis de ruta sin reutilizarlas, borrarlas o modificarlas.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-13).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](14-configura-y-comprueba-un-servicio-de-laboratorio.md).
