# 11 · Rectifica tu solución

[Volver a los ejercicios](11-practicas-faciles-predice-que-hara-cada-orden.md) · [Pistas](11-practicas-faciles-predice-que-hara-cada-orden-pistas.md)

La primera llamada obtiene un argumento; la segunda obtiene dos. `grep` no encuentra Azul y devuelve 1. El bucle llama tres veces a la función; en la última imprime `<>` porque recibió un argumento vacío.


```bash
nombre='Sala Norte'
muestra() {
  printf 'argumentos=%s\n' "$#"
  printf '<%s>\n' "$@"
}
muestra "$nombre"
muestra $nombre  # Separación intencional para comparar.
if printf '%s\n' Roja Verde | grep -F -- Azul; then
  printf 'hay coincidencia\n'
else
  printf 'no hay coincidencia: %s\n' "$?"
fi
for sala in 'Sala Norte' 'Sala Sur' ''; do
  muestra "$sala"
done
```

**Evidencia mínima:** Distingues un argumento de dos y conservas el nombre completo. No confundes no imprimir una coincidencia con encontrar una fila vacía. Puedes anticipar tres llamadas, incluso la del argumento vacío.
