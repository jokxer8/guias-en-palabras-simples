# Plan Maestro · Angular moderno desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**12 publicados · 12 pendientes.** La meta es construir interfaces verificables y mantenerlas con criterio, sin afirmar dominio profesional solo por completar la lectura.

| Capítulo | Tema | Comprueba que puedes… | Índice de referencia | Estado |
|---:|---|---|---|---|
| 01 | [Qué es Angular, entorno y primera aplicación](capitulos/01-que-es-angular-y-primera-app.md) | Distinguir framework, HTML, CSS, JavaScript y resultado visible. | 1, 52 | Publicado |
| 02 | [Componentes, plantillas, HTML/CSS y título](capitulos/02-componentes-plantillas-y-estilos.md) | Construir un cartel estático y corregir un selector de estilos. | 2, 5, 6 | Publicado |
| 03 | [Estado, enlace de datos y eventos](capitulos/03-estado-datos-y-eventos.md) | Predecir un cambio de estado, mostrarlo y responder a un evento. | 54, 3 | Publicado |
| 04 | [Condiciones, listas e identidad estable](capitulos/04-condiciones-listas-e-identidad.md) | Distinguir lista vacía, datos y seguimiento por identificador estable. | 10–12 | Publicado |
| 05 | [Comunicación entre componentes, entradas, salidas y vista](capitulos/05-comunica-componentes-con-entradas-y-salidas.md) | Comunicar un dato y una acción entre dos piezas. | 3, 8, 51 | Publicado |
| 06 | [Directivas, host y accesibilidad](capitulos/06-directivas-host-y-accesibilidad.md) | Aplicar una directiva sin perder acceso por teclado. | 4, 9 | Publicado |
| 07 | [Pipes, filtros y ordenamiento sin mutaciones](capitulos/07-pipes-filtros-y-ordenamiento.md) | Ordenar una copia y comprobar que los datos originales no cambian. | 7, 14, 15 | Publicado |
| 08 | [Servicios e inyección de dependencias](capitulos/08-servicios-e-inyeccion.md) | Compartir una responsabilidad mediante un servicio. | 23, 25, 56 | Publicado |
| 09 | [Ciclo de vida, limpieza y resize](capitulos/09-ciclo-de-vida-limpieza-y-resize.md) | Comprobar alta, cambio de tamaño y limpieza de recursos. | 21, 28 | Publicado |
| 10 | [Rutas, navegación y páginas hijas](capitulos/10-rutas-navegacion-y-paginas-hijas.md) | Navegar entre pantallas y una página hija sin perder la ruta esperada. | 17, 18, 50 | Publicado |
| 11 | [Guards, resolvers y carga diferida](capitulos/11-guards-resolvers-y-carga-diferida.md) | Distinguir navegación permitida de autorización efectiva del servidor. | 18, 32, 48 | Publicado |
| 12 | [Formularios dirigidos por plantilla](capitulos/12-formularios-dirigidos-por-plantilla.md) | Validar entradas sencillas y conservar un aviso de error. | 27, 29 | Publicado |
| 13 | Formularios reactivos y validación | Expresar validación en un modelo reactivo y comprobar casos límite. | 16, 27, 35 | Pendiente |
| 14 | Observables, RxJS, HTTP y errores | Consumir datos ficticios, distinguir vacío, carga y fallo. | 22, 43 | Pendiente |
| 15 | CRUD con API simulada y estados de interfaz | Crear, editar y retirar datos simulados, con estados verificables. | 36, 38 | Pendiente |
| 16 | Componentes dinámicos y estado compartido | Coordinar componentes dinámicos y estado compartido sin duplicarlo. | 19, 33, 41, 42, 63 | Pendiente |
| 17 | Rendimiento y detección de cambios | Medir cambios y explicar cuándo no optimizar; Zone.js como contexto histórico. | 26, 45, 53 | Pendiente |
| 18 | NgModules, bootstrap histórico, AOT y versiones | Leer NgModules y arranque histórico, distinguir del standalone moderno; no usar versiones sin soporte. | 13, 30, 31, 37, 55, 60 | Pendiente |
| 19 | Interfaz accesible, animaciones y ecosistema | Comprobar navegación accesible y respetar preferencias de movimiento; dependencias antiguas solo panorama. | 20, 39, 44, 46, 57, 58, 61, 62 | Pendiente |
| 20 | Seguridad, service worker, bibliotecas y empaquetado | Explicar límites de confianza, caché y empaquetado sin saltar sanitización, publicar paquetes ni servicios reales. | 24, 34, 40, 47, 59, 64, 65 | Pendiente |
| 21 | Pruebas, depuración y cobertura | Diseñar pruebas de fallos y contrastar cobertura; Protractor histórico, no instalar. | 2, 4, 14, 23, 41, 49, 66–69 | Pendiente |
| 22 | Prácticas fáciles | Entregar ejercicios de componentes y estado sin instrucciones completas. | Síntesis inicial | Pendiente |
| 23 | Prácticas intermedias | Integrar rutas, formularios y datos simulados. | Síntesis intermedia | Pendiente |
| 24 | Prácticas avanzadas | Construir y probar una aplicación ficticia documentada con rutas y datos simulados. | Síntesis acumulativa | Pendiente |

El [índice público del libro Angular 2+](https://goalkicker.com/Angular2Book/) orienta la cobertura, no la versión que se debe instalar. Es material histórico; las prácticas nuevas usan Angular moderno con API pública estable. Se contrastarán con [documentación oficial](https://angular.dev/overview) y [compatibilidad](https://angular.dev/reference/versions). AngularJS 1.x terminó soporte en enero de 2022. Las prácticas finales incluirán pistas y soluciones separadas.

## Recorrido acumulativo 3.2

| Tramo previsto | Capacidad acumulativa | Estado |
|---|---|---|
| 01 a 04 | Componente, estado y lista con casos discriminantes | Publicado; [evaluación](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) |
| 05 a 08 | Composición, directivas, pipes y servicio | Publicado; [evaluación](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) |
| 09 a 11 | Ciclo de vida y navegación | Publicado; [evaluación](practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) |
| 12 a 15 | Formularios, datos y estados | En desarrollo (12 publicado) |
| 16 a 18 | Organización, rendimiento y mantenimiento | Pendiente |
| 19 a 21 | Accesibilidad, seguridad y pruebas | Pendiente |
| 22 a 24 | Prácticas integradas por dificultad | Pendiente |

Cada cierre tiene o tendrá evaluación, rectificación específica, actividad de recuperación, ruta de refuerzo y rúbrica. El reloj de recuperación acumulativa inicia al terminar el módulo, no hoy. La [matriz](MATRIZ-DE-CONOCIMIENTOS.csv) incluye lo enseñado y lo futuro. [Preparación](PREPARA-TU-ENTORNO.md) · [Estándar 3.2](../../docs/educacion/ESTANDAR-EDITORIAL.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
