# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-distingue-lenguaje-biblioteca-y-clr.md) · [Pistas](01-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Mapa</summary>

El compilador genera ensamblado con IL; CLR ejecuta (JIT, etc.) y biblioteca proporciona tipos/funciones. Si mezclas destino con lenguaje, una app C# moderna no se vuelve Framework por estar escrita en C#.

</details>

<details>
<summary>Intermedia · Destino</summary>

C#, Framework 4.8, paquete de destino/referencias y herramientas apropiadas. Debes confirmar disponibilidad y build; el runtime moderno no sustituye el destino antiguo.

</details>

<details>
<summary>Difícil · Diagnóstico</summary>

Para legado comprueba Framework 4.8 y sus referencias; para moderno su propio SDK. Si falla por referencias faltantes, registra mensaje y requisito, no cambies destino. Sin entorno, pendiente.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
