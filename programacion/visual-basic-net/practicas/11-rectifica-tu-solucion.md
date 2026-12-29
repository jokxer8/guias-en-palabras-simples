# 11 · Rectifica tu solución

[← Capítulo](../capitulos/11-errores-y-depuracion.md) · [Pistas](11-pistas.md)

Consulta solo después de intentar; repite con los datos nuevos y registra ayuda.

## Fácil

<details>
<summary>Resultado y razonamiento</summary>

Resultados 24, Formato incorrecto y Fuera de rango, cada uno seguido del aviso final. Si Catch genérico confunde las dos causas, usa tipos separados; repite con 7 y texto "siete".

</details>

## Intermedia

<details>
<summary>Resultado y razonamiento</summary>

-1 y 0 son válidos como enteros pero se rechazan por la regla; 4 se muestra; tres da error de formato. Si validas antes de Parse no tienes un entero; después de convertir usa If cantidad > 0. Repite con 1 y -2.

</details>

## Difícil

<details>
<summary>Resultado y razonamiento</summary>

nada formato; 0 rechazo; 1→7, 3→21, 5→35; 6 rechazo; 2147483648 fuera de rango. En ningún rechazo hay total. Si se inicializó cantidad=0 y se calcula después del Catch, mueve cálculo al interior del Try y de la condición 1–5. Repite con 2 y -1.

</details>

## Repasos individuales

<details>
<summary>Rectificación 24 h, 7 días y 30 días</summary>

- **24 h:** 5 se convierte, cinco no; Finally corre en ambos.
- **7 días:** 1 rechazo, 2→8, 5→20, 6→24, 7 rechazo, x formato.
- **30 días:** 0 válido, -1 rechazo, S formato sin dato, 2 válido. Elimina asignación por defecto luego de Catch; distingue cero verdadero.

</details>
