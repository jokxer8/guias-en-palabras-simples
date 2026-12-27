# Rectifica los repasos individuales

[Volver a capítulos](../capitulos/README.md)

Consulta después de intentar las actividades. Las claves son expectativas razonadas; no certifican ejecución. Los repasos de módulo se encuentran enlazados únicamente desde el cierre correspondiente.

<a id="capitulo-01"></a>

## Capítulo 01 · crea una macro de practica segura

**24 h:** Inicio muestra Aula lista; al reemplazar su cadena, Fin. MsgBox solo presenta texto, no escribe celdas.

**7 días:** Dos procedimientos Sub/End Sub distintos, con un MsgBox cada uno; al ejecutar Aviso solo aparece su mensaje.

**30 días:** No habilitar macros desconocidas; leer la tabla sin ejecutar código y ensayar en un libro propio aislado.

[Regresa al capítulo](../capitulos/01-crea-una-macro-de-practica-segura.md).

<a id="capitulo-02"></a>

## Capítulo 02 · variables y funciones sencillas

**24 h:** 3, 0 y 4; los espacios son caracteres.

**7 días:** Len cuenta 3, 0, 2 respectivamente; String conserva los ceros del código.

**30 días:** El código es String y la cantidad Long; los ceros iniciales no representan una magnitud.

[Regresa al capítulo](../capitulos/02-variables-y-funciones-sencillas.md).

<a id="capitulo-03"></a>

## Capítulo 03 · celdas rangos y nombres

**24 h:** Suma 11; Cells(2,1) corresponde a A2; primer número fila, segundo columna.

**7 días:** Range("B2")/Cells(2,2) y Range("B4")/Cells(4,2), suma 11.

**30 días:** Cells(2,4) apunta D2; Cells(4,2) apunta B4.

[Regresa al capítulo](../capitulos/03-celdas-rangos-y-nombres.md).

<a id="capitulo-04"></a>

## Capítulo 04 · decisiones y arreglos

**24 h:** Las posiciones 1 y 3 cumplen mínimo, 2 no; 4 inválida, no leerla.

**7 días:** 0/4 rechazadas antes de acceder; 1 y 3 alcanzan mínimo.

**30 días:** Validar límites del arreglo antes de leer; luego evaluar valor, sin acceso inválido.

[Regresa al capítulo](../capitulos/04-decisiones-y-arreglos.md).

<a id="capitulo-05"></a>

## Capítulo 05 · recorre filas y detecta la ultima fila

**24 h:** Última 7 y recuento 2; sin A7 última 3 y recuento 1; no contar huecos.

**7 días:** Última 6 y 3 registros; tras retirar Z, última 4 y 2 registros.

**30 días:** La cantidad de posiciones no es la de datos; incrementar contador solo cuando la celda no esté vacía.

[Regresa al capítulo](../capitulos/05-recorre-filas-y-detecta-la-ultima-fila.md).

<a id="capitulo-06"></a>

## Capítulo 06 · hojas libros y referencias explicitas

**24 h:** 18, si se usó ThisWorkbook y hoja Datos; activar B no debe alterar la referencia.

**7 días:** Referencia al libro de la macro y hoja Datos de A; recupera 8 sin importar cuál esté activo.

**30 días:** ThisWorkbook.Worksheets("Datos") identifica A; ActiveWorkbook puede apuntar a B.

[Regresa al capítulo](../capitulos/06-hojas-libros-y-referencias-explicitas.md).

<a id="capitulo-07"></a>

## Capítulo 07 · tablas filtros y validacion

**24 h:** X y Z visibles, cantidad visible 1; la validación 1–5 rechaza 0, no borra filas.

**7 días:** A y C visibles, total visible 5; todas las cantidades están dentro de 1–4.

**30 días:** Total original 3 filas, visibles 2; limpiar filtro devuelve B, no altera registros.

[Regresa al capítulo](../capitulos/07-tablas-filtros-y-validacion.md).

<a id="capitulo-08"></a>

## Capítulo 08 · detecta duplicados sin eliminar

**24 h:** Q1,Q1,q1 forman grupo si se normaliza mayúsculas; R2 único y vacío se registra aparte.

**7 días:** Si se normaliza capitalización y se omite vacío, Z1/z1/Z1 grupo de tres; Y2/Y3 distintos.

**30 días:** La clave elegida (ID) controla duplicados; descripción igual no basta; preservar los originales.

[Regresa al capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md).
