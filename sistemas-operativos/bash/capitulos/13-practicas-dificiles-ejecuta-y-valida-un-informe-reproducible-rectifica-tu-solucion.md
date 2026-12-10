# 13 · Rectifica tu solución

[Volver al ejercicio](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible.md) · [Pistas](13-practicas-dificiles-ejecuta-y-valida-un-informe-reproducible-pistas.md)

Colócate en una carpeta temporal nueva con una copia de [`resumen.sh` del capítulo 12](12-practicas-intermedias-crea-un-resumen-a-partir-de-una-lista-rectifica-tu-solucion.md). Ejecuta el bloque en Bash sin `set -e`, porque algunos casos deben fallar:

```bash
printf 'Caja roja\t08\nCaja azul\t2' > 'lista del taller.tsv'
printf 'Caja roja\t08\nFila mala\tX\n' > 'lista inválida.tsv'
printf 'Filas: 2\nTotal: 10\n' > esperado.txt
cp -- 'lista del taller.tsv' original.tsv
bash resumen.sh 'lista del taller.tsv' > salida1.txt 2> aviso1.txt; a=$?
bash resumen.sh 'lista del taller.tsv' > salida2.txt 2> aviso2.txt; b=$?
bash resumen.sh 'lista inválida.tsv' > salida3.txt 2> aviso3.txt; c=$?
bash resumen.sh > salida4.txt 2> aviso4.txt; d=$?
if [[ $a == 0 && $b == 0 && $c == 2 && $d == 2 ]] &&
  [[ ! -s aviso1.txt && ! -s aviso2.txt && ! -s salida3.txt && ! -s salida4.txt ]] &&
  grep -qx 'Fila 2 inválida' aviso3.txt && grep -qx 'Uso: resumen.sh ARCHIVO' aviso4.txt &&
  cmp -s esperado.txt salida1.txt && cmp -s salida1.txt salida2.txt &&
  cmp -s original.tsv 'lista del taller.tsv'; then
  printf 'Pruebas correctas\n'
else
  printf 'Alguna prueba falló\n' >&2
fi
```

Si falla, imprime los cuatro códigos y abre por separado el informe y el aviso de ese caso. Un aviso esperado no es un defecto; lo importante es que no se mezcle con el informe.
