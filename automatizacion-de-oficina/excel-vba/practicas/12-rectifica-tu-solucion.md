# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-archivos-y-propiedades.md) · [Pistas](12-pistas.md)

Consulta solo después de intentar; repite con los datos nuevos y registra ayuda.

## Fácil

<details>
<summary>Resultado y razonamiento</summary>

a 4 bytes; b 0; c No encontrado. Un valor predeterminado 0 para c falsea existencia; devuelve mensaje independiente. Repite con d.txt de dos bytes.

</details>

## Intermedia

<details>
<summary>Resultado y razonamiento</summary>

Identifica carpeta A y 3 bytes. ActiveWorkbook puede apuntar a B y devolver ausencia incorrectamente; selecciona la macro de A por nombre de libro en el editor. Repite con B y ausencia.

</details>

## Difícil

<details>
<summary>Resultado y razonamiento</summary>

cero 0, falta no encontrado, datos 4. La rama ausencia debe finalizar antes de FileLen; no captures toda excepción como cero. Contrasta explorador en los tres; añade un archivo de 1 byte nuevo en copia.

</details>

## Repasos individuales

<details>
<summary>Rectificación 24 h, 7 días y 30 días</summary>

- **24 h:** u existe, 2; v ausente.
- **7 días:** Primero existe 0; segundo no encontrado; FullName distinto.
- **30 días:** Sin guardar se detiene; con copia local y Q devuelve 1 si nombre coincide.

</details>
