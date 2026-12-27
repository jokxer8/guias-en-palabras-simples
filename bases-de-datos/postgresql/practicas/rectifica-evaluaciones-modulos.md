# Rectifica evaluaciones acumulativas · postgresql

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## Módulo 1

**01–04 · Registro de turnos**

Tarifas 1.30,2.10,1.60; estados confirmado/no/pendiente. Nombre Elisa; los dos restantes se pueden mostrar sin nombre, solo ID3 era NULL. Retirada 28 dic 03:45 UTC y devolución local 28 dic 00:15.

**Por qué una respuesta incompleta no debe pasar:** Si se usa IS NOT TRUE para clasificar cerradas, el ID3 desconocido se mezcla con 2 false. Si se recorta sin conservar marca de origen, 2 y 3 se vuelven indistinguibles. Si se suma duración sin conservar zona, la fecha puede quedar mal interpretada.

**Repetición independiente:** Variante: 1/'Ana '/1.50/true,2/' '/2.30/false,3/NULL/0.00/NULL; inicio 2027-01-01 23:55−04 y retorno 15 min después.

[Regresa al módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-tablas-texto-y-null.md).

## Módulo 2

**05–09 · Seguimiento de entrega de paquetes**

RETURNING identifica ambas filas; UPDATE a F reversible conserva E tras ROLLBACK. Dos sensores; primer puesto este ID1 por empate y sur ID3. Tras disparador INSERT: Este y Sur con plazas, Norte llena; cambiar Sur a cero da llena y revertir restaura con plazas. Mínimo 2 devuelve Este y Sur; mínimo 4 no devuelve filas; CSV dos filas de datos más encabezado, mismo orden si consulta usa ORDER BY nombre.

**Por qué una respuesta incompleta no debe pasar:** Orden sin ID no garantiza primera venta ante empate; omitir zona global reduce resultados a una fila. Si faltan disparadores de UPDATE, se queda etiqueta antigua con plazas cero. Si CSV vacío contiene encabezado, no es fallo: compara consulta.

**Repetición independiente:** Variante: dos ventas Norte 1/15 y 7/15, Sur 5/20; estaciones 1 Norte0,2 Sur1,3 Este4. Cambia Este a 0, revierte y exporta mínimo1.

[Regresa al módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Repasa el capítulo 09](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md).

## Módulo 3

**10–15 · Recuperación de catálogo cultural**

GRANT SELECT(titulo) únicamente; prueba negativa separada y rollback ante error. Catálogo 3 filas, total6; pg_dump -Fc, pg_restore --list y destino nuevo, cotejar definición y filas. Reserva para continuidad, copia recuperable para borrado, FDW para consulta remota; no garantiza pérdida cero.

**Por qué una respuesta incompleta no debe pasar:** Una restauración sin Revista conserva suma 6 pero debe fallar conteo y filas. Un rol con SELECT en toda tabla incumple aunque SELECT(titulo) funcione. FDW permite consultar otra sede pero no recupera borrado; réplica puede propagarlo.

**Repetición independiente:** Variante: 1/Mapa/0,2/Libro/2,3/Revista/8; copia parcial sin Mapa y rol que puede leer ambos campos. Diseña rechazo con evidencia.

[Regresa al módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Repasa el capítulo 15](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md).
