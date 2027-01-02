# Rectificación acumulativa

<a id="modulo-1"></a>

## Módulo 1

[← Evaluación](EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Cierre 02](../capitulos/02-relaciona-modulos-controladores-y-vistas.md) · [Refuerzo 01](../capitulos/01-reconoce-angularjs-y-el-legado.md) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Continuación prevista](../PLAN-MAESTRO.md).

P confirma versión histórica, no estado de seguridad; conserva copia autorizada para análisis y migración. Q solo aporta indicio, no versión y no conviene AngularJS para una nueva aplicación pública. En puestos, SectorCtrl coincide; la propiedad sector original no corresponde a area. Reemplaza únicamente la asignación con `$scope.area = 'Sur';` y luego Oeste: predice «Sector Sur» y «Sector Oeste». En el original area no contiene esos valores. Si se recrea puestos con lista vacía se pierde el registro previo de SectorCtrl; recuperar sin lista vacía conserva el módulo.

La tabla de comparación prueba decisiones, no ejecución. Si te guiaste por el número de versión para concluir seguridad, vuelve a 01 y repite; si diste por resuelto el dato aunque difieren los nombres, vuelve a 02. Una tabla anotada o una traza gráfica es alternativa válida. Segundo encargo: módulo zonas, controlador ZonaCtrl, plantilla `{lugar}`, asignación `$scope.sitio = 'Patio';`, repite con Patio y Aula; inventario nuevo sin versión vs legado 1.7.9 documentado. Justifica igual criterio sin consultar clave: no puntúes una segunda oportunidad mediante simple copia.

<a id="recuperacion-1"></a>

## Recuperación 1

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

- 24 h: versión histórica comprobada de la agenda; conservar para migración; aplicación nueva mantenida con tecnología vigente, sin AngularJS.
- 7 días: sustituye la propiedad folio por codigo; predice los valores A5/B9 en la plantilla.
- 30 días: rechaza agregar lista vacía a la recuperación porque recrearía módulo y perdería el registro. Con llamada sin lista y nombres coincidentes se esperan Pausa y Continuar según el valor asignado.

<a id="modulo-2"></a>

## Módulo 2

[← Evaluación](EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Refuerzo 03](../capitulos/03-reconoce-componentes-y-sus-alias.md) · [Refuerzo 04](../capitulos/04-lee-directivas-de-presentacion-e-interaccion.md) · [Refuerzo 05](../capitulos/05-clases-estilos-opciones-y-plantillas.md) · [Cierre 06](../capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md) · [Rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

1. Etiqueta ficha-estacion, alias ficha. Estado presente siempre. Original desde false: sin clase, clase aplicada, clase aplicada; reparado con ficha.activa = !ficha.activa: sin clase, clase aplicada, sin clase. Desde true la primera pulsación queda true original, false reparado.
2. Original tras escoger S1/S2: pares S1/S1 y S1/S2. Reparación ng-model="ficha.codigo": S1/Conservar y S2/Conservar. Lista intacta. No importa cómo se visualice la selección inicial defectuosa: las dos elecciones son explícitas.
3. Original formatter: nota modelo inicial Conservar, vista inicial CONSERVAR, después de cada edición modelo invierno/verano. Reparado parser: modelo inicial Conservar, vista inicial Conservar; ediciones INVIERNO/VERANO. La transformación necesita ngModel del campo, no otro controlador. No se afirma transformación inmediata del texto visible.
4. Dos instancias de controller poseen propiedades inicializadas separadamente. En primer componente reparado selecciona S2 y escribe «invierno»: S2/INVIERNO. Segundo: S1/Conservar. Conserva el nombre ficha en ambas plantillas; no fija texto ni añade estado compartido.

Si acertaste el botón solo en una pulsación, vuelve a 04; si alteraste nota desde el selector, repasa 05; si cambiaste formatter por parser pero afirmaste mutación inicial, vuelve a 06. Si confundiste la identidad del alias con datos compartidos, repasa 03. Reintento independiente: componente fichaAula con alias sala; opciones A1/A2, codigo=A1, nota='Pendiente', activa=true. Aplica las tres reparaciones a fallos equivalentes, realiza dos pulsaciones y dos selecciones, edita nota a 'tarde' y 'mañana' y comprueba otra instancia antes de comparar. Guarda predicción y explicación, no una copia de esta clave.

<a id="recuperacion-2"></a>

## Recuperación 2

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

- 24 h: falso no clase, verdadero clase, presente siempre. Desde true la inversión pasa false/true; asignación fija true permanece true/true.
- 7 días: ng-model="zona.elegida"; original pares Z1/Z1, Z1/Z2; reparado Z1/Guardar, Z2/Guardar.
- 30 días: etiqueta ficha-zona; require ngModel del elemento. Original guarda w2/v5, corregido W2/V5 con parser; ambos modelo inicial z4. En ensayo de nota, código z4 y nota otro. Segunda instancia conserva z4/Conservar; no se comparte dato. Son trazas, no ejecución del legado.

<a id="modulo-3"></a>
## Módulo 3

[Encargo](EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Retorno al cierre](../capitulos/11-datos-compartidos-y-bindings.md).

Vista MAPA, LIBRO; fuente Mapa, Libro. Resultados 0,6; texto Zona: Sur y Zona: Norte sin config. Reasignación local conserva id 7/estado A del padre, mutación compartida cambia estado B. La salida con {id:7} no suministra codigo; con {codigo:7} recibe 7. Un digest comprueba enlaces y actualiza vista cuando corresponde; no crea copias de objetos. Para detectar el factor fijo equivocado usa 3, para decorador fijo prueba Sur, para filtro comprueba fuente y para salida usa otro ID. Repara conservando fuente y contrato.

**Recuperación:** 0 y 6, recibe 4. Texto Zona: Este, vista SOL/LUNA, fuente Sol/Luna. Evita mutación y emite acción con clave codigo y estado solicitado; usa 8 y 10 sin fijar ID.

Registra las ayudas usadas y repite los casos de recuperación. [Refuerzo](../capitulos/09-servicios-factories-y-constantes.md) · [Continúa 12](../capitulos/12-formularios-y-validacion.md). Modelo documental, sin ejecución del framework.
