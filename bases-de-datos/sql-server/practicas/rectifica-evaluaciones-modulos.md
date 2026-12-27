# Rectifica evaluaciones acumulativas · sql-server

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## Módulo 1

**01–04 · Ventanilla de repuestos**

Base activa y versión se obtienen con DB_NAME y SERVERPROPERTY. Precios válidos IDs 1,2,3 y el inválido ID4 nulo. Páginas 1,2 y luego 3. Vence 29 dic; controles 28 En plazo,29 Vence hoy,30 Vencido.

**Por qué una respuesta incompleta no debe pasar:** Usar CAST directamente sobre 'por revisar' aborta conversión; reemplazar resultado inválido por cero oculta el error. ORDER BY precio sin ID no garantiza desempate. CASE con >= para vencido clasifica mal el 29.

**Repetición independiente:** Variante: 4/Tapa/11.00,2/Piñón/11.00,5/Arandela/'sin dato',1/Cable/0.00; recepción 2027-01-30, plazo dos días, controles 31 ene,1 y 2 feb.

[Regresa al módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-variables-fechas-y-decisiones.md).

## Módulo 2

**05–09 · Solicitudes de reparación**

IDENTITY identifica, UNIQUE asegura comprobante y SEQUENCE suministra valor. Recepción2,Taller1,Archivo0. JSON/XML tienen tres filas y suma9; lote Papel5,Tinta4. Medir IO y plan del caso real; índice no garantiza menor lectura para cualquier distribución.

**Por qué una respuesta incompleta no debe pasar:** COUNT(*) tras LEFT JOIN da Archivo1 en vez de cero; un parser que omite fila cambia número/importe, uno que solo suma puede no localizar ID. Si el procedimiento mezcla llamadas, un segundo lote Cartón 2 no debe arrastrar Papel. Índice no equivale a menor tiempo; registra los datos medidos o pendiente.

**Repetición independiente:** Variante: áreas A,B,C; tickets 1/A,2/C; lote 1/Tinta/2,2/Papel/3,3/Tinta/4. XML cambia ID3 a 1. Comprueba discrepancia y lote nuevo Cartón 1.

[Regresa al módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Repasa el capítulo 09](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md).

## Módulo 3

**10–15 · Existencias del almacén**

Durante transferencia Cable4,Tuerca6,Fusible0; rollback devuelve 6,4,0 y total10. Backup con CHECKSUM, comprobar archivo y recuperar por separado; verificar 3 filas y cada valor. Vista muestra solo datos necesarios; lector autorizado puede consultarla, no tabla sensible ni modificar.

**Por qué una respuesta incompleta no debe pasar:** Una transferencia que resta y suma en Cable conserva total pero no cumple distribución. Una restauración sin Fusible conserva total 10 pero falta fila; prueba count y cotejo. VIEW no quita privilegios concedidos a tabla, comprueba cuenta real.

**Repetición independiente:** Variante: A/8,B/2,C/0; mover 3 de A a B, luego revertir. Copia ficticia sin C y cuenta que lee coste: documenta por qué no supera restauración y privacidad.

[Regresa al módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Repasa el capítulo 15](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md).
