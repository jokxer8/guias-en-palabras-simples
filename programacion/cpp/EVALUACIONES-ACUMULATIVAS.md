# C++ · Evaluaciones acumulativas por módulo

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/evaluaciones-acumulativas-rectificacion.md)

Prueba en carpeta desechable, sin datos reales. Conserva predicción, fuente, orden de compilación, salida observada, primer error y ayuda usada. No necesitas nuevas librerías.

<a id="modulo-1"></a>

## Después de 01–04 · Sesiones de mantenimiento

[Regresar al capítulo 04](capitulos/04-divide-tareas-en-funciones-y-usa-referencias.md) · [Refuerzo desde 01](capitulos/01-compila-y-ejecuta-tu-primer-programa.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1) · [Continuación recomendada](capitulos/05-guarda-una-coleccion-con-vector.md).


Un taller planifica sesiones de 15 minutos. Según la cantidad de sesiones, calcula su duración total en una función y clasifica la sesión como extensa si alcanza 45 minutos. Numera cada sesión e implementa una función que acumule los minutos mediante referencia.

**Datos:** 0, 2, 3 y 4 sesiones. **Entrega:** programa y resultados de cuatro pruebas; una variante que use > en lugar de >= falla para 3. Una función que acumula por valor deja el original a 0: contrasta los 30,45 y 60. **Aceptación:** acumulador igual al total calculado, límite de 45 incluido, cero sin sesiones y una sola clasificación final. Explica la diferencia entre valor de retorno y referencia.

<a id="modulo-2"></a>

## Después de 05–07 · Catálogo de herramientas

[Regresar al capítulo 07](capitulos/07-modela-una-ficha-con-struct-y-class.md) · [Refuerzo desde 05](capitulos/05-guarda-una-coleccion-con-vector.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2) · [Continuación recomendada](capitulos/08-cuida-la-duracion-de-tus-objetos-con-raii.md).


Crea un vector de títulos de herramientas con "Martillo", "Llave" y "Brocha". Busca "Llave" y "Nivel", ordena una copia conservando la colección original y crea una ficha de la herramienta encontrada. Implementa una clase de préstamo con una unidad disponible. Haz dos solicitudes. Añade también una prueba con "Llave" repetido al catálogo para asegurar que ordenar no elimina duplicados.

**Entrega:** catálogo, copia ordenada, estado de búsquedas y resultados del préstamo. **Aceptación:** el orden original no cambia, la búsqueda distingue presencia de ausencia, la ficha conserva el nombre, la clase protege el contador de valores negativos y rechaza el segundo préstamo. No conviertas la búsqueda fallida en una ficha nueva.

<a id="modulo-3"></a>

## Después de 08–10 · Informe de títulos legibles

[Regresar al capítulo 10](capitulos/10-lee-archivos-y-trata-errores.md) · [Refuerzo desde 08](capitulos/08-cuida-la-duracion-de-tus-objetos-con-raii.md) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3) · [Continuación recomendada](capitulos/11-practicas-faciles-explica-y-modifica-un-programa.md).


En una carpeta ficticia, crea un archivo con "Mar", una línea vacía y "Costa" sin salto al final. Organiza una función de carga o conteo en un encabezado e implementación propios y utiliza RAII para administrar el archivo. Distingue lectura válida, vacío y archivo ausente; conserva el código de salida. Escribe una nota de validación en una ruta nueva de prueba, verifica apertura y estado de escritura. Prueba además una ruta de escritura que sea un directorio de prueba. No sobrescribas materiales personales; una variante que cuenta líneas vacías debe fallar en dos títulos, y una que omite comprobar apertura debe fallar en la ruta ausente.

**Entrega:** .hpp, dos .cpp, archivos de prueba y registro de ejecución. **Aceptación:** dos títulos válidos, cero en archivo vacío, error en ausente; el enlace requiere ambas implementaciones; los recursos se liberan por alcance y una mala escritura no se anuncia como exitosa.

## Decide si avanzas

Registra cada módulo como «resuelto solo», «con pistas», «con rectificación» o «pendiente de ejecución». Rehazlo con nombres y cantidades diferentes en 24 horas; en 7 días combina dos capacidades y en 30 días trasládalas a otro caso. No es una certificación de competencia profesional.

**Evaluación acumulativa:** utiliza la [rúbrica común](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) de 100 puntos; 80 es un umbral orientativo solo si se cumplen los requisitos esenciales. Registra autonomía formativa por separado (0–4) y entorno pendiente; una nota no reemplaza prueba independiente.
