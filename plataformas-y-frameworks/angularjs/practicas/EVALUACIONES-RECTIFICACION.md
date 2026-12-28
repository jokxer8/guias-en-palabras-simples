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
