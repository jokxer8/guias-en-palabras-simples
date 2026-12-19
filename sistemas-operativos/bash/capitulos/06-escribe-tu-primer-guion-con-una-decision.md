# 06 · Escribe tu primer guion con una decisión

[Anterior](05-lee-el-codigo-de-salida.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](07-recorre-una-lista-sin-romper-nombres-con-espacios.md)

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

En Bash, la primera línea entra en una carpeta temporal. Ejecútala por separado: si indica un error, detente antes de crear `saluda.sh`. `cat` recibirá el texto entre las dos marcas `BASH`; las comillas de la primera impiden que el intérprete sustituya las variables mientras escribe el archivo.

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

`${1-}` convierte un primer argumento ausente en texto vacío. Si en otro ejercicio necesitas distinguir «ausente» de «vacío», comprueba primero cuántos argumentos llegaron con `$#`.

**Referencia:** [documentación oficial](https://www.gnu.org/software/bash/manual/html_node/Conditional-Constructs.html).

**Verificación editorial:** práctica reproducida con datos desechables.
