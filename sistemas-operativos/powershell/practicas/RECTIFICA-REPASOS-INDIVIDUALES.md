# Rectifica los repasos individuales

[Volver a capítulos](../capitulos/README.md)

Consulta después de intentar las actividades. Las claves son expectativas razonadas; no certifican ejecución. Los repasos de módulo se encuentran enlazados únicamente desde el cierre correspondiente.

<a id="capitulo-01"></a>

## Capítulo 01 · reconoce la consola y sus objetos

**24 h:** a.txt 0, b.txt 4; mostrar solo Name no cambia bytes.

**7 días:** Objetos A/3 y B/0; seleccionar Name oculta Length, conserva ambos.

**30 días:** La vista no altera el archivo; volver a listar Name/Length y comparar con fichas originales.

[Regresa al capítulo](../capitulos/01-reconoce-la-consola-y-sus-objetos.md).

<a id="capitulo-02"></a>

## Capítulo 02 · guarda datos en variables tipadas

**24 h:** Código 0008 String, cantidad 4 int, activo false Boolean.

**7 días:** String mantiene 0004; int 6 y bool verdadero.

**30 días:** Identificador no es cantidad; conservar texto y convertir únicamente magnitudes.

[Regresa al capítulo](../capitulos/02-guarda-datos-en-variables-tipadas.md).

<a id="capitulo-03"></a>

## Capítulo 03 · compara colecciones y toma decisiones

**24 h:** -gt 4 devuelve 5 y 9; -ge incluye también 4.

**7 días:** 0,3,4 con -le; 0,3 con -lt.

**30 días:** -lt excluye igualdad; usar -le y verificar 3,4,6.

[Regresa al capítulo](../capitulos/03-compara-colecciones-y-toma-decisiones.md).

<a id="capitulo-04"></a>

## Capítulo 04 · forma registros con cadenas y objetos

**24 h:** Sur limpio, cantidad 3 cumple; con 2 no cumple.

**7 días:** Este/4 cumple y Norte/1 no; Trim limpia nombre, no cantidad.

**30 días:** Normalización afecta nombre, no magnitud; preservar y comprobar ambas propiedades.

[Regresa al capítulo](../capitulos/04-forma-registros-con-cadenas-y-objetos.md).

<a id="capitulo-05"></a>

## Capítulo 05 · filtra objetos y exporta csv

**24 h:** A y C, 2 filas de datos; cantidades reimportadas son texto que debe convertirse para comparar magnitudes.

**7 días:** A,B; 2 filas de datos, Cantidad reimportada como texto.

**30 días:** Comparar texto lexicográfico no representa magnitud; convertir [int] y comprobar 1/3 admitidos, 12 excluido.

[Regresa al capítulo](../capitulos/05-filtra-objetos-y-exporta-csv.md).

<a id="capitulo-06"></a>

## Capítulo 06 · reutiliza un calculo con un modulo

**24 h:** 2×0 válido con total 0; 0×2 rechazado por cantidad no positiva.

**7 días:** 8,0 válidos; 0×8 rechazado por cantidad no positiva.

**30 días:** Validar cantidad antes de cálculo y emitir señal de rechazo distinta, no confundirla con total 0.

[Regresa al capítulo](../capitulos/06-reutiliza-un-calculo-con-un-modulo.md).

<a id="capitulo-07"></a>

## Capítulo 07 · distingue una salida de un error

**24 h:** a existe y puede estar vacío sin error; b ausente no se lee y se registra error.

**7 días:** A puede leerse sin texto; B error al leer, manejable según la lección.

**30 días:** El error de ruta ausente no prueba caída externa; registrar operación local y mensaje sin inferir otra cosa.

[Regresa al capítulo](../capitulos/07-distingue-una-salida-de-un-error.md).

<a id="capitulo-08"></a>

## Capítulo 08 · lee respuestas json de prueba

**24 h:** true lógico frente a "true" String; plazas 0 numérico.

**7 días:** Primer activo bool, segundo string; cantidad numérica en ambos.

**30 días:** Validar tipo booleano; false lógico no activo, true activo, cadena se rechaza como tipo indebido.

[Regresa al capítulo](../capitulos/08-lee-respuestas-json-de-prueba.md).

<a id="capitulo-09"></a>

## Capítulo 09 · ejecuta y revisa trabajos de prueba

**24 h:** Un trabajo terminado correctamente devuelve 4; durante ejecución estado inicial no es dato final.

**7 días:** Resultados 2 y 0 cuando ambos terminan; estado puede cambiar durante ejecución.

**30 días:** Comprobar estado y detalle/error separados; cero puede ser resultado válido.

[Regresa al capítulo](../capitulos/09-ejecuta-y-revisa-trabajos-de-prueba.md).

<a id="capitulo-10"></a>

## Capítulo 10 · previsualiza cambios y cuida credenciales

**24 h:** WhatIf de copia no crea fichero nuevo; mapa.txt se conserva y ficha.txt queda ausente.

**7 días:** WhatIf anticipa acción; destino no aparece, origen conserva A.

**30 días:** Previsualizar no ejecuta; comprobar existencia y contenido del destino en prueba autorizada futura, no afirmar copia.

[Regresa al capítulo](../capitulos/10-previsualiza-cambios-y-cuida-credenciales.md).

<a id="capitulo-11"></a>

## Capítulo 11 · comprueba version y comandos disponibles

**24 h:** Get-Location suele estar disponible; Get-FichasInexistente2027 no. Registrar versión/edición, no afirmar ejecución.

**7 días:** Get-Location disponible normalmente, inventado ausente; versión/edición determinan entorno.

**30 días:** Disponibilidad no prueba éxito; probar comando conocido solo en entorno propio cuando sea necesario.

[Regresa al capítulo](../capitulos/11-comprueba-version-y-comandos-disponibles.md).

<a id="capitulo-12"></a>

## Capítulo 12 · practica facil inventaria archivos

**24 h:** 3 archivos, 2 no vacíos y total 3 bytes.

**7 días:** 3 ficheros, 2 no vacíos, total 5 bytes; extensión .log separada.

**30 días:** Incluir el vacío en inventario total; distinguir total de no vacíos; tamaño total 5.

[Regresa al capítulo](../capitulos/12-practica-facil-inventaria-archivos.md).

<a id="capitulo-13"></a>

## Capítulo 13 · practica intermedia identifica duplicados

**24 h:** Inicialmente dos AA en grupo, tras AC ninguno si todos son distintos; no borrar.

**7 días:** Primer y tercero son duplicados; tras cambio no quedan iguales.

**30 días:** Tamaño no basta; agrupar huellas/contenido y conservar originales.

[Regresa al capítulo](../capitulos/13-practica-intermedia-identifica-duplicados.md).

<a id="capitulo-14"></a>

## Capítulo 14 · practica avanzada comando de revision auditable

**24 h:** WhatIf sin salida; destino ocupado se conserva; destino libre produce fichero si operación se ejecuta correctamente.

**7 días:** WhatIf sin CSV, nuevo genera dos filas, ocupado se conserva; originales intactos.

**30 días:** Separar origen/destino, rechazar destino existente, comprobar bytes y ausencia/presencia según cada caso.

[Regresa al capítulo](../capitulos/14-practica-avanzada-comando-de-revision-auditable.md).
