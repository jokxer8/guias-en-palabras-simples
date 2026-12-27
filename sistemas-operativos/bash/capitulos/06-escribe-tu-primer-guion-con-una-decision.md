# 06 · Escribe tu primer guion con una decisión

[Anterior](05-lee-el-codigo-de-salida.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **argumento y código de salida** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`${1-}` toma primero o vacío; `[[ -n ... ]]` revisa texto; `if` decide; `>&2` envía a error y `exit` devuelve estado.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Una misma orden debe decir si recibió un nombre o si falta el dato. No quieres editar el archivo para cada prueba.

Reutilizarás dos cosas: el código de salida del capítulo 05 y las comillas del 02. `${1-}` toma el primer argumento o usa texto vacío si falta; `[[ -n "$nombre" ]]` comprueba que hay texto. `if` usa esa respuesta para elegir el bloque `then` o `else`; `>&2` envía el aviso por la salida de errores y `exit 2` deja un estado distinto de éxito. Antes de ver el bloque completo, dibuja las dos rutas y asigna el mensaje a cada una.

## ¿Por qué?

Decidir una vez en el guion evita repetir comprobaciones a mano.

## ¿Para qué?

Para usar los argumentos, en lugar de guardar un nombre fijo en el guion.

## ¿Cómo?

```text
Nombre con texto → saludo (0). Sin texto → aviso (2).
```

En Bash, la primera línea entra en una carpeta temporal creada por `mktemp -d`. Los caracteres `$(...)` toman la ruta que devolvió esa orden; las comillas conservan rutas con espacios. Ejecútala por separado: si falla, detente antes de crear el archivo. `>` escribe en un archivo (puede sobrescribirlo; por eso usamos una carpeta nueva). `<<'BASH'` entrega las líneas hasta encontrar una línea que diga solo BASH: las comillas evitan sustituir variables mientras se escribe. Esta es preparación auxiliar; si prefieres, guarda manualmente en un editor únicamente el contenido entre ambas marcas como `saluda.sh`. `#!` indica el intérprete; aquí también podemos invocarlo explícitamente con `bash saluda.sh`. `printf` muestra texto en la salida normal, `>&2` en la de errores. `$?` guarda el estado de la última orden, consúltalo inmediatamente tras ejecutar el guion.

```bash
cd "$(mktemp -d)"
cat > saluda.sh <<'BASH'
#!/usr/bin/env bash
nombre=${1-}
if [[ -n "$nombre" ]]; then
  printf 'Hola, %s\n' "$nombre"
else
  printf 'Falta el nombre.\n' >&2
  exit 2
fi
BASH

bash saluda.sh 'Ana María'
printf 'Estado: %s\n' "$?"
bash saluda.sh
printf 'Estado: %s\n' "$?"
```

## ¿Cuándo usarlo?

Cuando quieres tratar de forma distinta un dato válido y uno ausente.

## Comprueba el resultado

Con el nombre se conserva el espacio y el estado es `0`; sin argumento se muestra el aviso y el estado es `2`. Prueba también `bash saluda.sh ''`: un nombre vacío debe dar el mismo aviso. Ahora adapta el mensaje para pedir el nombre de una sala. Conserva el resultado `2` cuando falte el dato y prueba con `Sala Norte` para comprobar que la condición no corta el espacio.

## Un paso más

`${1-}` convierte un primer argumento ausente en texto vacío. Si en otro ejercicio necesitas distinguir «ausente» de «vacío», comprueba primero cuántos argumentos llegaron con `$#`. Una condición de Bash también puede ejecutar un guion: `if bash saluda.sh ...; then` utiliza su estado de salida (0 = éxito, distinto de 0 = fallo). No es necesario capturar texto para decidir. Esta idea recupera el capítulo 05.

**Referencia:** [documentación oficial](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html).

**Verificación editorial:** práctica reproducida con datos desechables.

### Mapa de la idea · Decisión en un guion

Lee el recorrido sin asumir un resultado: Entrada → Condición → Rama elegida → Resultado que se verifica.

~~~mermaid
flowchart LR
 A["Entrada"] --> B["Condición"] --> C["Rama elegida"] --> D["Resultado que se verifica"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** En saluda.sh, prueba '' y «Ana Peña» y ninguna entrada. Para la intermedia, utiliza la copia temporal indicada. En aula.sh, prueba «Sala Norte», ningún argumento y argumento vacío.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice saludo o aviso con argumento vacío. | Ficha con predicción para argumento vacío y estado observado del guion. |
| Intermedia · transfiere | Guarda una copia del guion como saluda_prueba.sh y quita únicamente las comillas que rodean la variable del argumento de printf; prueba Ana Peña entre comillas, Ana sola y ausencia. Restáuralas. | Compara salida y estado de versión original, defectuosa y restaurada. Explica por qué un estado de éxito no garantiza un saludo correcto. |
| Difícil · decide | Diseña un guion análogo que reciba una etiqueta de aula y avise si falta, sin introducir comandos nuevos. | Guion con etiqueta nueva, condición de ausencia y dos casos de prueba; conserva espacios y distingue estado de error. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-06) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-06).

**Recuperación activa:**

- **24 horas:** Una etiqueta «Biblioteca» y otra entrada vacía: escribe el estado y canal de salida esperados antes de ejecutar.
- **7 días:** usa el guion saluda.sh con «Sala Norte», un nombre sin espacios y ausencia; después comprueba con `if bash saluda.sh 'Sala Norte'; then printf 'Continúa\n'; else printf 'Detente\n'; fi`. Cambia solo la llamada por `bash saluda.sh` y explica por qué se elige otra rama.
- **30 días:** prepara el guion `aula.sh` y una segunda orden que solo anuncie «Lista preparada» cuando el guion termine con éxito. Prueba una etiqueta compuesta y ausencia; registra si se imprimió el anuncio y el estado de la llamada original. No llames de nuevo al guion para obtener el estado. [Rectifica tras intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-06). Los intervalos son orientativos.
- **Recuperación del módulo 03 (después de finalizarlo):** [7 días](../EVALUACIONES-ACUMULATIVAS.md#recuperación-03) y [30 días](../EVALUACIONES-ACUMULATIVAS.md#transferencia-03), con los requisitos de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 03. Intenta [la evaluación acumulativa del módulo 03](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-03) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](07-recorre-una-lista-sin-romper-nombres-con-espacios.md).
