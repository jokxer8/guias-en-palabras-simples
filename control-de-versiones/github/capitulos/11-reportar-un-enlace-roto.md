# 11 · Reporta un enlace roto con un issue que se pueda comprobar

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-respuestas-en-discussions.md) · [Siguiente →](12-revisar-un-cambio-pequeno.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras issue y reproducción.

Enlace roto puede ser ruta incorrecta o destino inaccesible; reproducir es repetir mismos pasos; criterio cita ruta y resultado.

**Predice antes de comprobar:** Predice qué comprobación descarta falta de permiso; cambia referencia ficticia.

**Antes de empezar:** Usa el repositorio privado. El enlace de esta práctica se prepara aparte del ejemplo anterior. Consulta: [02](02-primer-issue.md), [04](04-ramas-y-pull-requests.md).

**Meta:** dejar una descripción que otra persona pueda seguir sin preguntarte dónde está el error. Usa tu repositorio privado de práctica, `mi-primer-proyecto`. **Tiempo estimado:** 12 minutos.

Una ruta dice en qué carpeta se busca un archivo. Si el README busca `docs/guia-rapida.md` y el archivo vive en `ayuda/`, la referencia y el archivo no coinciden. En el issue separarás **qué viste**, **qué esperabas** y **cómo sabrás que se arregló**.

## 1. Reproduce el problema con datos de práctica

**¿Por qué?** «El enlace no funciona» no dice si el problema es la ruta, el acceso o la rama.

**¿Para qué?** Para que la persona que revise pueda llegar al mismo punto usando los mismos pasos.

**¿Cómo?** Si el ejemplo del capítulo 01–04 no tiene esta estructura, agrega al final del README, en la rama predeterminada de tu repositorio privado, una sección «Práctica 11–12» con `[Guía rápida](docs/guia-rapida.md)` y `[Preguntas frecuentes](docs/preguntas-frecuentes.md)`. Comprueba que esos nombres aún no existen. En una carpeta `ayuda/`, crea `guia-rapida.md` y `preguntas-frecuentes.md` con el encabezado `# Guía rápida` en el primero y `# Preguntas frecuentes` en el segundo. Desde el README, abre «Guía rápida» y anota qué ocurre. Luego abre el archivo correcto desde la lista de archivos del repositorio, usando la misma cuenta y la misma rama. Así verificas que el documento existe pero el enlace apunta a otra carpeta.

**¿Cuándo usarlo?** Cuando un enlace, botón o instrucción falla y puedes repetir el problema sin tocar un proyecto real.

![Maqueta de GitHub: el README apunta a docs/guia-rapida.md, mientras el archivo confirmado vive en ayuda/guia-rapida.md.](../../../assets/interfaz/11-1-ruta-rota.svg)

## 2. Escribe un issue que diga qué se considera resuelto

**¿Por qué?** Quien corrige necesita distinguir lo que pasó de lo que debía pasar.

**¿Para qué?** Para acordar una comprobación sencilla antes de empezar a cambiar archivos.

**¿Cómo?** Abre **Issues** → **New issue** en tu repositorio privado. Antes de crear uno, busca «Guía rápida» en la lista de issues para reutilizarlo si ya lo abriste. Adapta este texto a lo que viste y guarda el número asignado. Si Issues no está disponible, conserva el borrador en una nota y no abras la tarea en un repositorio ajeno.

~~~text
Título: El enlace «Guía rápida» del README no abre el documento

Cómo verlo:
1. Abre README.md en la rama predeterminada.
2. Pulsa «Guía rápida», en «Práctica 11–12».

Resultado observado: el enlace apunta a docs/guia-rapida.md y no abre.
Resultado esperado: abre ayuda/guia-rapida.md.
Criterio de cierre: al pulsar el enlace se ve el título «Guía rápida».
Alcance: este issue cubre solo ese enlace; el de preguntas frecuentes queda aparte.
~~~

**¿Cuándo usarlo?** Cuando puedes describir un fallo y decir con qué prueba sabrás que quedó corregido. Omite datos de acceso y capturas que revelen información privada.

![Maqueta del formulario de un issue: el cuerpo separa pasos, resultado observado, resultado esperado y criterio de cierre.](../../../assets/interfaz/11-2-issue-claro.svg)

**Ponlo a prueba:** Inventa un título para el reporte que mencione el lugar y el problema. Si solo ves una página que no abre, explica qué comprobarías para distinguir una ruta equivocada de un problema de acceso.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** desde el README puedes reproducir el fallo; desde la carpeta correcta puedes abrir el archivo; y el issue permite repetir ambas comprobaciones. Deja el issue abierto para el capítulo 12.

</details>

[GitHub Docs: crear un issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)

## Tres retos independientes

Maqueta A: README apunta guía.zip, no existe el archivo. Para comparar ramas, en main falta docs/guia.md y en ensayo existe. Para el difícil el dueño abre el enlace de esa misma revisión y el invitado recibe acceso denegado.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta reporte para archivo guía.zip ausente en proyecto propio. **Aceptación:** Incluye ruta, pasos, resultado observado y esperado para permitir la reproducción por otra persona.

### Intermedia · transfiere

Compara enlace relativo en rama inicial y rama de trabajo. **Aceptación:** Identifica las dos ramas y sus rutas, conservando evidencia separada de lo que abre y lo que no.

### Difícil · decide

Un enlace privado funciona para dueño pero no invitado; separa diagnóstico y criterio. **Aceptación:** Presenta una comprobación que distinga acceso restringido de destino ausente y una decisión que preserve los permisos.

**Diagnóstico:** Si enlace abre para autor pero no lector, revisa visibilidad sin hacer público.

[Pistas graduales](../practicas/11-pistas-3-0.md) · [Rectifica tu solución](../practicas/11-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Reporte: portada apunta a manual.zip inexistente en revisión R; redacta pasos y esperado.
- 7 días: Main: docs/mapa.md ausente; ensayo lo incluye. Compara enlaces y referencias.
- 30 días: Enlace abre para dueño, invitado ve acceso denegado. Separa permiso de existencia y no hagas público el repo.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 12](12-revisar-un-cambio-pequeno.md).
