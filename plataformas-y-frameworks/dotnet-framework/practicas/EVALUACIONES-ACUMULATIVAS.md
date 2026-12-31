# Evaluaciones acumulativas · .NET Framework desde cero

[← Capítulos](../capitulos/README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Resuelve con un archivo o esquema propio, antes de abrir [criterios de rectificación](EVALUACIONES-RECTIFICACION.md). Combina los conceptos de cuatro capítulos; entrega casos ejecutados o predicciones claramente marcadas, un error diagnosticado y explicación de tus decisiones.

<a id="modulo-1"></a>

## Módulo 1

**Inventario en consola Windows · capítulos 01–04**

Documenta destino y componentes de una app de práctica Framework 4.8. Limpia descripción «  Regla  », formatea fecha 2027-04-09 y decimal 2.50 con dos culturas; filtra [3,0,7,1] por menores que 3, ordena y cuenta.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra autonomía 0–4 aparte de la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

**Recorrido:** [cierre del módulo](../capitulos/04-organiza-datos-con-colecciones-tipos-y-linq.md) · [refuerzo desde capítulo 01](../capitulos/01-distingue-lenguaje-biblioteca-y-clr.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](EVALUACIONES-RECTIFICACION.md#modulo-1). Continúa con [capítulo 05](../capitulos/05-entiende-memoria-gc-y-jit.md) cuando puedas resolverlo sin instrucciones completas.

**Criterios discriminantes y datos completos:** Fija culturas en-US y es-ES con formato F2 para decimal y yyyy-MM-dd para fecha. Cambia filtro de <3 a <=3 y luego <0; compara consulta con original. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-1"></a>

### Recuperación del módulo 1

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Un ejecutable Framework 4.8 usa una lista [3,0,3] y filtro <=3. Explica qué conservar al ordenar y qué distinguir entre compilación y ejecución.

- **7 días:** Destino Framework 4.8, texto "  Tiza ", fecha 2027-05-01 y precio 0.00; filtra [2,0,5,2] por <=2.
- **30 días:** Un colega formatea 4.50 con coma y cree que cambió el número; fecha fija 2027-05-09; consulta [6,1,0,3] por <3, luego <=3. Explica cultura y prueba umbral.

[Rectifica luego de intentar las actividades](EVALUACIONES-RECTIFICACION.md#recuperacion-1).

<a id="modulo-2"></a>

## Módulo 2

**Intercambio de fichas · capítulos 05–08**

Usa clase Ficha con nombre/cantidad/unidad y una lista; crea alias y una lista independiente. Valida dos códigos ficticios con regla del ejemplo, guarda uno en caché y retíralo. En directorio único guarda JSON/XML de una ficha, comprime y extrae en carpeta diferente; comprueba campos y que no cambiaste origen.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra autonomía 0–4 aparte de la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si falla algún criterio esencial, repite después de 24 h con datos distintos.


**Recorrido:** [cierre del módulo](../capitulos/08-intercambia-datos-json-y-xml.md) · [refuerzo desde capítulo 05](../capitulos/05-entiende-memoria-gc-y-jit.md) · [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [rectificación](EVALUACIONES-RECTIFICACION.md#modulo-2). Regresa a la portada y revisa los requisitos del próximo tramo previsto en el Plan Maestro.

**Criterios discriminantes y datos completos:** Datos concretos: lista inicial contiene Ficha Regla/2/unidad, alias y lista independiente vacía. Agrega Ficha Tiza/0/caja por alias. Regla de código \A[A-Z]{2}\z, prueba AB, A, ab. Guarda únicamente AB y retíralo. Serializa Tiza/0/caja con atributos del ejemplo; en copia omite DataMember de Unidad. Comprueba destino ZIP ocupado con centinela sin reemplazar. Evalúa la respuesta por criterios observables; una operación omitida o un resultado sin evidencia no satisface el requisito correspondiente.

<a id="recuperacion-2"></a>

### Recuperación del módulo 2

Comienza a contar estos intervalos el día en que completes todos los capítulos **y su evaluación acumulativa**. No son requisito de una lección anterior.

- **24 h:** Dibuja un alias de una lista y una copia independiente. Explica qué se comparte en memoria y qué requiere serializar, leer y comprobar datos al restaurar.

- **7 días:** Lista [Ficha Mesa/1/pieza], alias y lista nueva; agrega por alias Ficha Silla/0/pieza. Valida AA, Aa, AAA, guarda AA y retíralo; serializa Silla a ambos formatos en directorio nuevo.
- **30 días:** Proyecto con datos Tiza/0/caja y JSON sin Unidad; XML conserva campo. ZIP anterior está ocupado. Diagnostica contrato y ruta, comprueba sin borrar y entrega copia recuperada.

[Rectifica luego de intentar las actividades](EVALUACIONES-RECTIFICACION.md#recuperacion-2).


Usa las recuperaciones concretas de cada módulo, al completar el tramo correspondiente. No se declara dominio profesional o aprendizaje demostrado hasta evaluación real.


**Evaluación acumulativa:** [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) con criterios esenciales de funcionamiento, protección de datos y seguridad; 80/100 orientativo, no se aprueba sin cumplirlos. Registra grado de ayuda 0–4 aparte y repite caso equivalente si falta dominio.

<a id="modulo-3"></a>

## Módulo 3

**Informe de almacén y diagnóstico de entrega · capítulos 09–12**

Sin instalar paquetes ni conectarte a otro entorno, trabaja con este catálogo ficticio. El proyecto es Framework 4.8, referencia fija a paquete P 1.2 que documenta soporte para 4.8 desde origen aprobado. El catálogo incluye P 2.0 para .NET 8 y no contiene dependencias indirectas declaradas. Explica qué versión conservarías y por qué. No realices descargas.

Tabla Material (Nombre texto de hasta 30 caracteres, Cantidad entero), filas: Papel/1, Cinta/3, Tinta/5. Prepara solo la copia descrita en capítulo 10, o traza con estos datos. Diseña consulta mínima con parámetro Int y orden por Nombre; prueba límites 3 y 5, y prueba adicional 6 sin filas. Compara con la variante estricta. No construyas el SQL concatenando valores.

Usa la interfaz IPrecio de capítulo 11: proveedores 2 y 8, cantidad 3. Conserva Total y registra ambos resultados. En la regla Cajas del capítulo 12, prepara pruebas para 0, 4, 5, 8 y 9: entrada entre 1 y 8, se requieren cajas de cuatro piezas sin omitir unidades. Si una prueba falla, registra dato, síntoma, causa posible, reparación y reintento. Contrasta una implementación con comparación estricta en el extremo superior, otra que trunca la división y otra que fija el precio en 2. El enunciado no pide instalar herramientas.

**Entregable:** ficha de versión/destino, texto fijo y parámetros de cada consulta, trazas, regla independiente y pruebas, diagnóstico razonado y límites de entorno. Si hay Windows/LocalDB autorizados, usa solo una base nueva de práctica; sin entorno, presenta predicciones, no salidas ejecutadas.

**Rúbrica adaptada:** comprensión 15 (objetivo, datos, restricciones), planificación 15 (orden, predicciones, comparación), funcionamiento 25 (versionado, consulta, regla sustituible, pruebas), errores y límites 15 (detecta variantes), organización y calidad 10 (separa regla, dato y entorno), pruebas 10 (coteja casos y variantes), documentación y justificación 10 (explica decisiones y limitaciones) según [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Usa sus niveles discretos, no inventes nota si no hay observación. Los requisitos esenciales son no tocar producción, consulta parametrizada, conservar regla al sustituir proveedor y distinguir error de resultado. Umbral orientativo 80/100 con esos requisitos.

Ayuda: documentación y capítulos previos permitidos; registra si usaste las [pistas de evaluación](EVALUACIONES-PISTAS.md). [Rectificación específica](EVALUACIONES-RECTIFICACION.md#modulo-3) solo tras entregar. [Cierre](../capitulos/12-diagnostica-errores-y-prueba-reglas.md) · [Refuerzo 09](../capitulos/09-gestiona-dependencias-con-nuget.md) · [Próximo tramo pendiente](../PLAN-MAESTRO.md).

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

Los intervalos comienzan tras finalizar módulo y evaluación.

- **24 h:** Proveedores 5 y 9, cantidad 2: predice totales y qué cambia al sustituirlos; Cajas(8) debe satisfacer regla de 12.
- **7 días:** Material del enunciado, compara mínimo 1 y 4 usando parámetro, y costo de 5 piezas a precio 3 por caja. Indica resultados y operación independiente.
- **30 días:** Un ejecutable destinado a Framework 4.8 necesita P 1.2 y un colega propone P 2.0 solo .NET 8. Su reporte devuelve todas las filas con mínimo 6, y Cajas(3) devuelve cero. Diseña revisión de tres causas y casos que distinguen regla correcta, sin instalar nada.

[Rectifica después de intentar](EVALUACIONES-RECTIFICACION.md#recuperacion-3).

<a id="modulo-4"></a>

## Módulo 4

**Monitor de avisos de una biblioteca · capítulos 13–16**

Trabaja únicamente con las siguientes trazas y fichas ficticias. La interfaz recibe tres tareas A, B, C. A termina bien; B falla; C queda sin revisar. La etiqueta debe indicar tareas terminadas correctamente sobre total y distinguir el fallo del éxito. Predice el resultado y explica dónde esperar sin bloquear la interfaz.

Un cliente reutilizado recibe A=200 con texto «aviso», B=299 vacío, C=300 con texto y D=sin respuesta por transporte. Regla: muestra aviso únicamente con 2xx y texto no vacío. Traza resultados y ciclo de vida de cada respuesta; contrasta comparación >=200 sin límite y condición que ignora el contenido.

Referencia confiable: archivo de práctica con bytes UTF-8 «abc», sin salto. Dos copias contienen abc y abd. Propón comparación SHA-256 y explica por qué no conserva una credencial ni acredita identidad por sí sola. Una contraseña de usuario y una credencial recuperable exigen mecanismos distintos. No uses secretos reales ni pegues resultados de autenticación.

Fichas de extensiones: aplicación Framework 4.8 x64; A de origen autorizado, Framework 4.8 x64; B aprobada .NET 8 x64; C Framework 4.8 x86 nativa; D Framework 4.8 x64 origen desconocido. Clasifica candidatas sin ejecutar. Describe qué significa typeof(int).Name y si invoca métodos. No cargues componentes.

**Entregable:** predicción, traza, tabla de resultados y razones, variantes rechazadas y reintento. Si hay entorno autorizado, separa estado de ejecución, herramientas y salida real; en papel registra pendiente. **Criterios esenciales:** no ocultar error ni inventar estado HTTP; preservar recursos, no exponer secretos, no aceptar componentes por nombre; corregir comparación y verificar casos nuevos.

**Rúbrica:** comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10 y documentación 10, con niveles discretos de la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Umbral orientativo 80/100 solo con criterios esenciales; no inventes puntuación ni confundas autonomía formativa y ejecución. Ayuda permitida: documentación, capítulos y [pistas](EVALUACIONES-PISTAS.md#modulo-4), registrando grado. [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-4) después de intentar. [Cierre](../capitulos/16-conoce-interoperabilidad-y-extensibilidad.md) · [Refuerzo 13](../capitulos/13-coordina-tareas-hilos-y-progreso.md) · [Próximo tramo](../PLAN-MAESTRO.md).

<a id="recuperacion-4"></a>

### Recuperación del módulo 4

Empieza intervalos tras completar capítulos y evaluación.

- **24 h:** dos tareas, una exitosa y otra fallida; respuesta 204 vacía: explica progreso, estado y aviso.
- **7 días:** 200 y 500 con texto; una huella de referencia y una credencial recuperable: distingue finalidad, recursos y protección.
- **30 días:** sistema Framework 4.8 x64 con DLL COM x86 y otra compatible sin origen; informe HTTP 300 con texto; un colega registra la contraseña de servicio. Redacta tres rechazos, alternativas y pruebas sin operar servicios.

[Rectifica después de intentar](EVALUACIONES-RECTIFICACION.md#recuperacion-4).
