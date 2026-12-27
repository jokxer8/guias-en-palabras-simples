# 09 · Valida argumentos y evita sobrescribir datos

[Anterior](08-reutiliza-una-comprobacion-con-funciones.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](10-genera-un-informe-repetible.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **argumentos y evitación de cambios** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`$#` cuenta argumentos; `=~` usa patrón; `set -C` evita sobrescribir archivos regulares con `>` en el entorno controlado.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Vas a guardar una nota con Bash. Si olvidas el nombre o escribes el de una nota existente, el guion debe avisarte y dejar tus archivos intactos.

Vuelve a los argumentos y códigos de salida de los capítulos 05 y 06. `$#` cuenta cuántos datos recibió el guion; `=~` contrasta el nombre con un patrón y `set -C` protege un archivo regular existente ante `>`. Un nombre válido puede no ser un destino disponible. Antes de ejecutar, separa cómo debe responder un nombre inválido de cómo debe responder un nombre válido que ya existe.

## ¿Por qué?
La redirección normal `>` reemplaza el contenido de un archivo existente. Comprobar el nombre antes de usarla es necesario, pero otra ejecución podría crear el archivo entre la comprobación y la escritura.

## ¿Para qué?
Un **argumento** es un dato que escribes después de la orden. Aquí el guion exige uno, limita su forma y usa `noclobber` (`set -C`) cuando abre la salida para evitar reemplazar un archivo regular. Los nombres se evalúan en una carpeta temporal propia, no en una ubicación compartida.

## ¿Cómo?

![ARGUMENTO: Un nombre válido; DESTINO: No existe; APERTURA: Sin sobrescribir; RESULTADO: Nota nueva](../assets/09-esquema.svg)

```text
¿Un nombre .txt válido? ── no ──→ Avisa (2)
           sí
¿La salida ya existe o no se puede crear? ── sí ──→ Avisa (1)
           no
Escribe una nota nueva (0)
```

Crea una carpeta temporal con `practica=$(mktemp -d) && cd "$practica"`. Guarda lo siguiente con el nombre `nota.sh`.

```bash
#!/usr/bin/env bash
if (( $# != 1 )) || [[ ! ${1-} =~ ^[[:alnum:]][[:alnum:]_-]*\.txt$ ]]; then
  printf '%s\n' 'Uso: bash nota.sh nombre.txt (sin rutas ni espacios)' >&2
  exit 2
fi

salida="./$1"
if [[ -e $salida || -L $salida ]]; then
  printf 'No se toca un destino existente: %s\n' "$salida" >&2
  exit 1
fi
if ! ( set -C; printf '%s\n' 'Nota de práctica' > "$salida" ); then
  printf 'No pude crear %s\n' "$salida" >&2
  exit 1
fi
```

Prueba en esta carpeta con `bash nota.sh nota.txt`, repite la misma llamada y prueba luego `bash nota.sh` y `bash nota.sh ../nota.txt`. Para ver el código de salida ejecuta `printf '%s\n' "$?"` inmediatamente después de cada llamada.

## ¿Cuándo usarlo?
Cuando un guion pide un nombre de salida a otra persona y escribir encima de un archivo sería un error.

## Comprueba el resultado
La primera ejecución devuelve 0. La segunda devuelve 1 aunque el nombre parezca válido. Sin argumento y con una ruta fuera de la carpeta devuelve 2. Cambia la nota de prueba a mano y vuelve a intentar: Bash debe conservar tu texto.

## Un paso más
`-L` detecta también un enlace simbólico cuyo destino no existe. Este ejemplo no pretende proteger rutas controladas por otras personas: usa un directorio privado y no ejecutes el guion con permisos elevados.

**Fuente:** [GNU Bash: opción noclobber](https://www.gnu.org/software/bash/manual/html_node/The-Set-Builtin.html).

## Comprueba tu autonomía

**Datos para las actividades:** La carpeta desechable contiene «existente.txt» con texto fijo «no cambiar». Intenta «../ajeno.txt», «nueva.txt» dos veces y ninguna entrada. No uses rutas reales.

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice resultado para nombre inválido frente a válido pero existente. | Dos nombres clasificados con motivo separado: estructura y disponibilidad del destino. |
| Intermedia · transfiere | En carpeta temporal, prueba un nombre nuevo y repítelo; compara bytes del primero. | En carpeta temporal, documenta creación inicial, rechazo al repetir y comparación de bytes del primero. |
| Difícil · decide | Diseña tres pruebas: cero argumentos, ruta fuera de la carpeta y archivo válido existente, sin tocar datos ajenos. | Tres casos definidos con predicción, estado, mensaje y conservación del contenido; ningún dato ajeno se toca. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-09) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-09).

**Recuperación activa:**

- **24 horas:** Con «a.txt» presente y «b.txt» ausente, predice los códigos al invocar sin argumentos, con a.txt y dos veces con b.txt.
- **7 días:** En una carpeta privada creada con `mktemp -d`, guarda el guion nota.sh de este capítulo; crea una nota existente «acta.txt» que diga «conservar» y deja «libre.txt» ausente. Prueba acta.txt, «dos palabras.txt» y libre.txt; registra por separado código, aviso y contenido, y vuelve a comprobar que acta.txt no cambió.
- **30 días:** Diseña una prueba de regresión para detectar un guion que escribe antes de validar: crea una nota existente «control.txt» con texto único, en carpeta privada desechable. Ejecuta el guion correcto con control.txt, sin argumento, y con nombre nuevo «salida.txt» dos veces. Verifica los estados y compara el contenido de control.txt antes y después; la segunda llamada al nombre nuevo tampoco debe reemplazarlo. No ejecutes una variante realmente destructiva.

[Contrasta estos dos repasos después de intentarlos](../RECTIFICA-REPASOS-INDIVIDUALES.md#capítulo-09). Los plazos son orientativos y comienzan al estudiar esta lección. La recuperación del módulo tiene su propio calendario a partir del cierre de todo el tramo.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](10-genera-un-informe-repetible.md).
