# 02 · Rectifica tu solución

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

## Rectificación de los tres retos

### Fácil · Portada de taller

Define title, author, date; maketitle los muestra. Usa fecha literal.

### Intermedia · Dos diseños

Sin opción el título comparte página; con titlepage aparece aparte. La sección conserva texto.

### Difícil · Portada vacía

Añade maketitle si falta; define date literal en la segunda. Comprueba título y fecha sin alterar resumen.

Contrasta el criterio, no una coincidencia literal de código. Comprueba otra variante antes de marcar resuelta la práctica; registro y compilación reales siguen pendientes.
