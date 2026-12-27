# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-prepara-la-portada-de-tu-primer-informe.md) · [Pistas](02-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Taller</summary>

Taller de lectura, Equipo A, 3 de marzo de 2027; fecha literal. No uses \today si quieres fecha fija; revisa ausencia de maketitle.

</details>

<details>
<summary>Intermedia · Variantes</summary>

Mismos metadatos, portada separada en segunda variante y Contexto después. Si título se repite, busca dos maketitle; conserva las fuentes separadas.

</details>

<details>
<summary>Difícil · Diagnóstico</summary>

Ficha 1 recupera portada; ficha 2 conserva 7 de julio (especifica año si necesario). Ejecuta ambas correcciones por separado y verifica fecha/título.

</details>

<details>
<summary>Solución de la actividad guiada original</summary>

[Capítulo](../capitulos/02-prepara-la-portada-de-tu-primer-informe.md) · [Pistas](02-pistas.md)

Una solución posible:

```latex
\documentclass[titlepage]{article}
\usepackage[T1]{fontenc}
\title{Huerta escolar: seguimiento de diciembre}
\author{Grupo B}
\date{15 de diciembre de 2026}
\begin{document}
\maketitle
\section{Resumen}
Plantamos seis lechugas y registramos su crecimiento.
\end{document}
```

**Comprueba:** Pon «Huerta escolar: seguimiento de diciembre», «Grupo B» y una fecha fija. Activa `titlepage`. Comprueba dos páginas: portada y resumen.

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
