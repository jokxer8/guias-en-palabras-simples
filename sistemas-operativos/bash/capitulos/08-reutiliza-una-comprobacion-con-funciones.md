# 08 · Reutiliza una comprobación con funciones

[Anterior](07-recorre-una-lista-sin-romper-nombres-con-espacios.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](09-valida-argumentos-y-evita-sobrescribir.md)

## Antes de seguir

Primero separa definir de llamar: `es_archivo_regular() { … }` da nombre a una regla; `es_archivo_regular "$ruta"` la usa con un dato. `local` limita ese nombre a la función y `[[ -f … ]]` comprueba si la ruta es de un archivo regular. El `if` exterior lee ese estado. Para una carpeta, predice si la ruta puede existir y aun así entrar en `else`.

Un guion revisa varios archivos. Si copias la regla para cada uno, algún día cambiarás una copia y olvidarás las demás.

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
