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

<a id="modulo-2"></a>
## Módulo 2 · Capítulos 05–08: una feria con fichas compartidas

[Cierre](../capitulos/08-servicios-e-inyeccion.md) · [Refuerzo composición](../capitulos/05-comunica-componentes-con-entradas-y-salidas.md) · [Host](../capitulos/06-directivas-host-y-accesibilidad.md) · [Vista](../capitulos/07-pipes-filtros-y-ordenamiento.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-2) · [Rectificación específica](EVALUACIONES-RECTIFICACION.md#modulo-2).

**Encargo:** integra cuatro piezas en un tablero ficticio, usando los fragmentos de los capítulos indicados y el mismo anfitrión. No es obligatorio combinarlas en un único archivo: entrega componentes o fragmentos identificados y explica qué importa cada uno.

1. Recibe una entrada de nombre en cada una de dos tarjetas «Arcilla» y «Papel»; el botón nativo Seleccionar emite el nombre actual y el padre lo registra. La segunda entrada cambia a «Tinta» antes del segundo clic; comprueba que cambiar una entrada no emite.
2. Una directiva reutilizable marca un botón «Favorito», comienza false, refleja clase y aria-pressed en ambos estados. Comprueba que se alcanza por Tab y activa por Enter/Espacio en un entorno Angular, o declara la comprobación pendiente y traza prevista.
3. Lista (id 8,'A',10),(6,'B',2),(1,'B',2),(4,'C',0). Presenta nombres en mayúsculas, filtra límites 2 y 11; usa orden numérico por cupos, desempata por ID y conserva fuente. Para cada cambio, informa claves y aviso de lista vacía.
4. Dos vistas gastan del mismo servicio raíz, que inicialmente tiene 3 fichas. Gastar dos solo si saldo >= 2. Traza inicial, dos intentos alternados y llamada directa después del saldo insuficiente; repite con saldo exacto 2.

**Entregable:** código o traza explicada, predicción, comprobaciones y diagnóstico de un defecto plausible por pieza (salida fija, aria fija, sort sobre fuente o comparación incompleta, instancias separadas o guarda débil). Distingue ambiente de lectura/prueba real. Consulta 05–08 como referencia; registra las ayudas sin mirar rectificación antes del intento.

**Esenciales:** comunicación actual sin emisión accidental, host nativo y estado coherente, filtro/empate/fuente conservada, saldo común con límite exacto y no negativo. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos) comprensión 15, planificación 15, funcionamiento 25, errores/límites 15, organización 10, pruebas 10, explicación 10; puntúa con descriptores discretos. ≥80 y esenciales observados para acreditar; si no hay ejecución real, esa parte sigue pendiente.

**Recuperación después del cierre:** 24 h: segunda tarjeta cambia de «Lana» a «Hilo»; predice selección al clic y saldo común desde 2 tras dos gastos de uno. 7 días: lista (9,'X',6),(2,'Y',3),(1,'Y',3), filtra desde 3, traza ambas listas; marca botón desde true un clic. 30 días: compara dos diseños de tablero: proveedor local por vista y sort sobre la fuente frente a proveedor raíz y copia ordenada; datos (9,'A',4),(1,'A',2), saldo inicial 2, dos intentos. Detecta cambios indebidos en orden y cupos y repara; verifica estado accesible de un botón que empieza false. [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-2) después del intento. Continúa 09 al publicarse en el [Plan Maestro](../PLAN-MAESTRO.md).

<a id="modulo-3"></a>
## Módulo 3 · Capítulos 09–11

[Retorno al cierre 11](../capitulos/11-guards-resolvers-y-carga-diferida.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-3) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3).

Una sala de mapas recibe visitantes. El componente de aviso registra un listener resize al abrirse y lo retira al cerrarse; se abre, cambia tamaño, cierra, vuelve a cambiar tamaño y reabre. La ruta /sala tiene hija mapa predeterminada e hija horario; la ruta desconocida muestra error. El aviso de acceso exige fichas >=2 en /sala/mapa y un resolver devuelve «Mapa disponible» en clave aviso. Trabaja con fichas 1,2,3. Traza número de listeners vivos en los cinco momentos, dirección final y encabezado de /sala, /sala/horario, /otra, y guardia/resolver para los tres valores. Para las pruebas de navegación general usa fichas 3. Localiza tres defectos independientes: listener no retirado, comodín primero y guardia >2. Explica por qué el servidor debe autorizar por separado.

**Entregable:** tablas, predicción, reparación, explicación y evidencia del entorno. Ayuda: consulta los capítulos ya publicados y pistas después de intentar. **Esenciales:** limpieza de recursos, ruta hija y coincidencia, frontera exacta, separación de navegación y autorización. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos): comprensión 15, planificación 15, funcionamiento 25, errores 15, organización 10, pruebas 10, explicación 10; ≥80 y esenciales observados; sin ejecución real no se acredita esa parte.

<a id="recuperacion-3"></a>
**Recuperación después del cierre:** 24 h: desde cerrado, abrir y cerrar; mínimo 1 con 0,1. 7 días: hija predeterminada horario, /sala y /sala/mapa con tres fichas. 30 días: guardia >4 para política mínimo 4 y listener permanece tras cierre; repara y contrasta 3,4,5 y apertura/cierre. [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3) · [Refuerzo 09](../capitulos/09-ciclo-de-vida-limpieza-y-resize.md) · [Refuerzo 10](../capitulos/10-rutas-navegacion-y-paginas-hijas.md) · [Continúa 12](../capitulos/12-formularios-dirigidos-por-plantilla.md).
