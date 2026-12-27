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
