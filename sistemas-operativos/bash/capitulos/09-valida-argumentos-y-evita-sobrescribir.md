# 09 · Valida argumentos y evita sobrescribir datos

[Anterior](08-reutiliza-una-comprobacion-con-funciones.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](10-genera-un-informe-repetible.md)

## Antes de seguir

Vuelve a los argumentos y códigos de salida de los capítulos 05 y 06. `$#` cuenta cuántos datos recibió el guion; `=~` contrasta el nombre con un patrón y `set -C` protege un archivo regular existente ante `>`. Un nombre válido puede no ser un destino disponible. Antes de ejecutar, separa cómo debe responder un nombre inválido de cómo debe responder un nombre válido que ya existe.

Vas a guardar una nota con Bash. Si olvidas el nombre o escribes el de una nota existente, el guion debe avisarte y dejar tus archivos intactos.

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
