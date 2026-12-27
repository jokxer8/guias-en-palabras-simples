# 08 · Reutiliza una comprobación con funciones

[Anterior](07-recorre-una-lista-sin-romper-nombres-con-espacios.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](09-valida-argumentos-y-evita-sobrescribir.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **condición y retorno** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`nombre() { ...; }` define función, `local` limita variable, `[[ -f ... ]]` consulta archivo regular; `if` usa código.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo datos ficticios en Bash de práctica; no utilices permisos elevados ni archivos ajenos.

Un guion revisa varios archivos. Si copias la regla para cada uno, algún día cambiarás una copia y olvidarás las demás.

Primero separa definir de llamar: `es_archivo_regular() { … }` da nombre a una regla; `es_archivo_regular "$ruta"` la usa con un dato. `local` limita ese nombre a la función y `[[ -f … ]]` comprueba si la ruta es de un archivo regular. El `if` exterior lee ese estado. Para una carpeta, predice si la ruta puede existir y aun así entrar en `else`.

## ¿Por qué?
Una sola regla es más fácil de mantener y probar que varias copias casi iguales.

## ¿Para qué?
Una **función** es un bloque con nombre. Recibe un dato y puede devolver un código: cero significa éxito; cualquier código distinto de cero indica otro resultado.

## ¿Cómo?

```text
Guion pasa una ruta → función pregunta «¿es un archivo regular?»
                                         │
                                 0: sí / 1: no
                                         ↓
                                el bucle decide qué mostrar
```

En Bash, ejecuta el bloque completo. La práctica escribe solo en una carpeta temporal nueva y no borra nada.

```bash
(
    laboratorio=$(mktemp -d) || exit 1
    printf '%s\n' 'Material ficticio' > "$laboratorio/nota inicial.txt" || exit 1

    es_archivo_regular() {
        local ruta="${1-}"
        [[ -f "$ruta" ]]
    }

    rutas=("$laboratorio/nota inicial.txt" "$laboratorio/no existe.txt" "$laboratorio")
    for ruta in "${rutas[@]}"; do
        if es_archivo_regular "$ruta"; then
            printf 'Archivo: %s\n' "$ruta"
        else
            printf 'No es archivo regular: %s\n' "$ruta"
        fi
    done
)
```

`local` mantiene la variable dentro de la función. `[[ -f ... ]]` comprueba si la ruta apunta a un archivo regular; un directorio no pasa. Al ser la última orden de la función, su código de salida es el que recibe `if`.

## ¿Cuándo usarlo?
Cuando varias partes del guion hacen la misma comprobación, o cuando quieres separar la decisión del texto que se muestra.

## Comprueba el resultado
Una línea comienza por `Archivo:` y dos por `No es archivo regular:`. La positiva conserva el espacio en `nota inicial.txt`. Que una ruta pase `-f` no significa que su contenido sea correcto.

## Un paso más
Para archivos reales, un enlace simbólico a un archivo regular puede pasar `-f`. Si el ejercicio requiere excluir enlaces, añádelo como regla explícita y pruébalo aparte.

**Fuente:** [Manual de Bash: funciones](https://www.gnu.org/software/bash/manual/html_node/Shell-Functions.html).

**Verificación editorial:** Práctica reproducida con Bash y datos ficticios.

### Mapa de la idea · Regla reutilizable

Lee el recorrido sin asumir un resultado: Datos de entrada → Función definida → Llamada y resultado → Comprueba casos límite.

~~~mermaid
flowchart LR
 A["Datos de entrada"] --> B["Función definida"] --> C["Llamada y resultado"] --> D["Comprueba casos límite"]
~~~

## Comprueba tu autonomía

Usa únicamente textos y archivos ficticios, en una carpeta desechable si hay escritura. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Predice resultado para carpeta existente frente a archivo regular. | Predicción razonada para carpeta y archivo, separando existencia de tipo regular. |
| Intermedia · transfiere | Aplica una misma función a dos archivos de práctica y una carpeta; registra resultado, no datos reales. | Tres invocaciones de una misma función; registra el estado y tipo de ruta de cada una. |
| Difícil · decide | Diseña una función única para comprobar tres rutas distintas, con una ausente, evitando lógica duplicada. | Una única definición utilizada en tres rutas, incluida ausente; evidencia distintos resultados sin repetir la lógica. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-08) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-08).

**Recuperación activa:** mañana, vuelve a explicar la diferencia entre condición y retorno sin mirar. En siete días, modifica la ficha intermedia con otro dato y justifica el cambio. En treinta días, plantea un caso nuevo sobre esta tarea y comprueba si puedes decidir sin consultar la solución. Ajusta los intervalos a tu disponibilidad.

**Autoevaluación:** marca «sin ayuda», «una pista», «varias pistas», «consulté solución» o «solo lectura»; repite si todavía no puedes explicar el resultado.
