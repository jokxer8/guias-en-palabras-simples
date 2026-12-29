# Evaluaciones acumulativas · Angular

[Plan Maestro](../PLAN-MAESTRO.md) · [Rúbrica 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos)

<a id="modulo-1"></a>
## Módulo 1 · Capítulos 01–04: registro de puestos de feria

[Cierre del módulo](../capitulos/04-condiciones-listas-e-identidad.md) · [Refuerzo 01–02](../capitulos/02-componentes-plantillas-y-estilos.md) · [Refuerzo 03](../capitulos/03-estado-datos-y-eventos.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-1) · [Rectificación específica](EVALUACIONES-RECTIFICACION.md#modulo-1).

**Encargo:** prepara el anfitrión con título de pestaña «Feria» y selector compatible. El componente muestra h1 «Puestos», azul marino sobre blanco. Una señal de permisos comienza en 3: botón Usar que consume uno por clic si aún quedan. Otra señal representa puestos inicialmente vacíos. Botones Cargar, Cambiar orden y Vaciar reemplazan esa lista con los conjuntos siguientes, independientes de permisos:

- Cargar: id 25 «Arte» y id 9 «Arte», en ese orden.
- Cambiar orden: id 9 «Arte» y id 25 «Arte» en ese orden.
- Vaciar: sin puestos.

El aviso «No hay puestos» se muestra solo si la lista queda vacía; cuando hay puestos muestra ID y nombre de cada uno, con identidad estable. No se exige backend ni almacenamiento, solo estos datos y botones conocidos. 

**Entregable:** los dos archivos del laboratorio o fragmentos completos claramente identificados para anfitrión y componente, una predicción primero, pruebas de cuatro clics Usar, y de las cuatro listas (inicio y tres acciones), con claves anotadas. Demuestra que lista y permisos son independientes (carga después de consumir dos permisos) y pestaña no cambia. Contrasta una alternativa deliberadamente incorrecta (por ejemplo rastrear por posición) sin exponer datos reales. No consultes rectificación antes de entregar el primer intento. Aplica alternativas válidas si preservan requisitos.

**Esenciales:** montaje compatible, actualización por clic hasta cero con bloqueo, no confundir aviso con lista, claves únicas y estables en orden invertido con nombres iguales, conservación de permisos y título. Rúbrica de siete criterios: comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y explicación 10. Usa descriptores discretos del [instrumento](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos); funcionamiento comprende todas las transiciones y ambos datos separados. Acredita solo con ≥80 y todos esenciales observados; si falta entorno, entrega traza y deja ejecución pendiente. No asignar competencia profesional.

**Recuperación tras cerrar módulo:** a 24 h, predice consumo desde 2 y clave del registro 25 tras invertir; a 7 días, usa títulos «Sala», «Agenda», permisos 1 y lista única id 3 «Mesa» para repetir montaje, bloqueo y vaciado; a 30 días, caso transferencia: selecciona entre dos diseños, uno con track por nombre y otro por id, para pares id 14 «Café», id 6 «Café» que cambian de orden; además el método de consumo desde 4 guarda siempre 2. Detecta ambos defectos y justifica cómo comprobarlos con estados interiores. Consulta [la rectificación](EVALUACIONES-RECTIFICACION.md#modulo-1) tras intentar.

**Retorno/continuación:** vuelve a los refuerzos pertinentes y repite con otros datos; después continúa 05 cuando esté publicado ([Plan](../PLAN-MAESTRO.md)).
