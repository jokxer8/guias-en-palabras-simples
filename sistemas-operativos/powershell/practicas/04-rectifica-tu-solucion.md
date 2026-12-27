# 04 · Rectifica tu solución

[Capítulo](../capitulos/04-forma-registros-con-cadenas-y-objetos.md) · [Pistas](04-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Nombre</summary>

Nombre Norte, cantidad 4, estado bajo mínimo. Si se conserva espacio, verifica llamada Trim(); el texto fuente debe preservarse.

</details>

<details>
<summary>Intermedia · Igualdad</summary>

Taller/Centro/5 no bajo; Taller/Centro/4 bajo. Si ambos son bajo, quizá empleaste -le. Conserva los dos estados.

</details>

<details>
<summary>Difícil · Dos fichas</summary>

Primera bajo, segunda no bajo. No uses un objeto de salida compartido que sobrescriba ambos; verifica que origen conserva 0 y 9.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

Limpia `'  Taller de lectura '.Trim()`, define `@{ Zona = 'Este'; Minimo = 5 }`, asigna `$cantidad = 5` y usa `Materiales = $cantidad` y `BajoMinimo = $cantidad -lt $ajustes['Minimo']`. El nombre queda `Taller de lectura`, la zona `Este` y `BajoMinimo` vale `False` porque 5 no es menor que 5.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
