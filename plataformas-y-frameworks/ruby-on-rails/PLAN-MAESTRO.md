# Plan Maestro · Ruby on Rails desde cero

[← Portada](README.md) · [Capítulos](capitulos/README.md) · [Catálogo](../../README.md)

**2 publicados · 24 pendientes.** Objetivo: construir aplicaciones web locales verificables desde cero, sin afirmar dominio profesional por lectura.

| Capítulo | Tema | Comprueba que puedes… | Índice de referencia | Estado |
|---:|---|---|---|---|
| 01 | [Qué es Rails y cómo viaja una petición](capitulos/01-que-es-rails-y-la-web.md) | Separar datos, coordinación y presentación; distinguir Ruby y Rails | 1, 6, 7, 21 | Publicado |
| 02 | [Prepara un entorno y pide tu primer recurso](capitulos/02-entorno-y-primer-recurso.md) | Comprobar versiones, proyecto, ruta y recurso local | 1, 15, 16, 27 | Publicado |
| 03 | Rutas, verbos HTTP y controlador | Identificar petición y acción sin confundir lectura y escritura | 2, 21, 48 | Pendiente |
| 04 | Vistas y ERB/HTML mínimo | Presentar información variable y no confundir datos con diseño | 4, 39 | Pendiente |
| 05 | Modelo, Active Record y migración SQLite | Crear un esquema local de prueba y distinguir filas de estructura | 3, 5, 9 | Pendiente |
| 06 | Leer y consultar registros | Consultar sin modificar y comprobar ausencia | 13, 3 | Pendiente |
| 07 | Formularios y parámetros permitidos | Aceptar solo campos autorizados | 39, 54, 21 | Pendiente |
| 08 | Crear, editar y validar | Impedir registros inválidos y mostrar el error | 12, 9, 54 | Pendiente |
| 09 | Borrado controlado y mensajes | Confirmar retirada ficticia y comprobar registros restantes | 3, 21 | Pendiente |
| 10 | Asociaciones y restricciones de BD | Probar relación y consistencia de referencias | 11, 46, 61 | Pendiente |
| 11 | Filtros, orden, paginación y N+1 | Contrastar consulta, orden e identidad | 13, 6 | Pendiente |
| 12 | Transacciones, bloqueos y consistencia | Comprobar todo o nada y concurrencia controlada | 31, 40, 62 | Pendiente |
| 13 | Autenticación local y sesiones | Separar identidad y sesión sin credenciales reales | 10, 50, 66 | Pendiente |
| 14 | Autorización, CSRF y escape | Rechazar operaciones sobre recursos no autorizados | 25, 21, 65 | Pendiente |
| 15 | Archivos locales y Active Storage | Validar tamaño y tipo de archivo ficticio | 19 | Pendiente |
| 16 | Assets, layout, navegación, I18n y tiempo | Probar idioma y formato sin duplicar lógica | 17, 28, 29, 63 | Pendiente |
| 17 | Jobs, correo en modo test y Action Cable | Distinguir respuesta inmediata y tarea diferida, sin envíos | 8, 14, 52, 58 | Pendiente |
| 18 | API JSON y estados HTTP | Distinguir representación y estado de respuesta | 36, 50, 59 | Pendiente |
| 19 | Pruebas unitarias, integración y sistema | Diseñar prueba negativa y confirmar restauración | 41, 51, 55 | Pendiente |
| 20 | Logs, depuración y Active Support | Leer un fallo sin registrar datos sensibles | 32, 34, 38 | Pendiente |
| 21 | Caché, rendimiento y recursos | Medir antes y después y detectar dato obsoleto | 20, 57 | Pendiente |
| 22 | Configuración, seguridad y actualizaciones | Separar secretos, versiones y entornos | 16, 22, 23, 24, 30, 65, 68, 73 | Pendiente |
| 23 | Panorama de despliegue y ecosistema | Evaluar dependencias históricas y actuales sin desplegar | 18, 26, 33, 35, 37, 42–45, 47, 49, 53, 56, 60, 64, 67, 69–72 | Pendiente |
| 24 | Prácticas fáciles | Resolver retos iniciales de rutas, vistas y datos | Síntesis inicial | Pendiente |
| 25 | Prácticas intermedias | Integrar formularios, datos y reglas de negocio | Síntesis intermedia | Pendiente |
| 26 | Prácticas avanzadas | Construir una solución de laboratorio con pruebas y recuperación | Síntesis acumulativa | Pendiente |

## Alcance y referencia histórica

El [índice GoalKicker](https://goalkicker.com/RubyOnRailsBook/) contiene 73 temas de 2018, procedentes de Stack Overflow Documentation (texto atribuido por el editor bajo CC BY-SA). La correspondencia se refiere a sus temas, no a la reproducción de sus contenidos. El recorrido usa ejemplos originales, [Rails mantenido](https://guides.rubyonrails.org/) y su [política de mantenimiento](https://guides.rubyonrails.org/maintenance_policy.html). Rails 5 y Turbolinks se tratan como contexto histórico, no instalación recomendada. Los temas de servicios externos o gemas especializadas (Maps, Mongoid, pagos, Heroku, Amazon RDS, Hyperloop, Elasticsearch, Prawn, engines, decoradores, estados y recetas avanzadas) quedan en panorama 23: requisitos, riesgos y alternativas; no se prometen ejercicios completos, despliegue ni activación de cuentas. RSpec, Factory Girl histórico y serializadores se contrastarán sin exigir paquetes adicionales. Autenticación/autorización se aborda con mecanismos oficiales mantenidos, no se copia la tecnología antigua.

## Recorrido acumulativo 3.2

| Tramo | Capacidad acumulativa | Estado |
|---|---|---|
| 01–04 | Petición, ruta, controlador y presentación | En desarrollo, 02 publicado; evaluación al cierre 04 |
| 05–08 | Datos, migraciones, formularios y validación | Pendiente |
| 09–12 | Integridad, relaciones y transacciones | Pendiente |
| 13–16 | Identidad, protección, archivos y presentación | Pendiente |
| 17–20 | Tareas, API, pruebas y diagnóstico | Pendiente |
| 21–23 | Rendimiento, seguridad y decisión de despliegue | Pendiente |
| 24–26 | Tres prácticas integradas y evaluación final | Pendiente |

Los cierres tendrán evaluación, cuatro pistas por reto, rectificación, retorno, refuerzo y rúbrica. La recuperación acumulativa comienza al cierre de cada tramo. [Matriz](MATRIZ-DE-CONOCIMIENTOS.csv) · [Preparación](PREPARA-TU-ENTORNO.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). No se exige Ruby futuro: cada lección enseña primero sus piezas imprescindibles y enlaza a capítulos ya publicados cuando existan.
