# 12 · Rectifica tu solución

[Volver a los ejercicios](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista.md) · [Pistas](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-pistas.md)

El ejemplo válido devuelve «Filas: 2» y «Total: 8», con código 0. El vacío devuelve 3; una fila inválida devuelve 2 y el resumen queda vacío. La entrada nunca se abre para escritura.

Guarda este guion como `resumen.sh` en una carpeta temporal y ejecútalo con Bash.

```bash
#!/usr/bin/env bash
if (( $# != 1 )) || [[ ! -f $1 || ! -r $1 ]]; then
  printf 'Uso: resumen.sh ARCHIVO\n' >&2
  exit 2
fi

total=0
filas=0
tab=$'\t'
while IFS= read -r linea || [[ -n $linea ]]; do
  nombre=${linea%%"$tab"*}
  cantidad=${linea#*"$tab"}
  if [[ $linea != *"$tab"* || -z $nombre || ! $cantidad =~ ^[0-9]{1,6}$ ]]; then
    printf 'Fila %s inválida\n' "$((filas+1))" >&2
    exit 2
  fi
  total=$((total + 10#$cantidad))
  filas=$((filas+1))
done < "$1"

if (( filas == 0 )); then
  printf 'Lista vacía\n' >&2
  exit 3
fi
printf 'Filas: %d\nTotal: %d\n' "$filas" "$total"
```

```bash
printf 'Cable largo\t03\nPlaca base\t5' > lista.tsv
: > vacia.tsv
printf 'Cable largo\t03\nOtra fila\tx\n' > invalida.tsv
bash resumen.sh lista.tsv
bash resumen.sh vacia.tsv; printf 'estado=%s\n' "$?"
bash resumen.sh invalida.tsv; printf 'estado=%s\n' "$?"
```

**Evidencia mínima:** El resultado conserva los nombres para validar y cuenta 2 filas con total 8. El vacío tiene su propio aviso/estado y el dato inválido no produce resumen parcial. Las dos salidas son iguales, y la entrada no se modifica.
