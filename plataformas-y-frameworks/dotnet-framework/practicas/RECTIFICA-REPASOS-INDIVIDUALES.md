# Rectifica los repasos individuales

[Volver a capítulos](../capitulos/README.md)

Consulta después de intentar las actividades. Las claves son expectativas razonadas; no certifican ejecución. Los repasos de módulo se encuentran enlazados únicamente desde el cierre correspondiente.

<a id="capitulo-01"></a>

## Capítulo 01 · distingue lenguaje biblioteca y clr

**24 h:** Referencias para compilar; CLR/runtime compatible para ejecutar. Fuente y ensamblado son etapas distintas.

**7 días:** Fuente → compilador/referencias → ensamblado → CLR/runtime; comprobar destino.

**30 días:** Compilación y ejecución son etapas distintas; verificar runtime/compatibilidad y registrar pendiente si falta.

[Regresa al capítulo](../capitulos/01-distingue-lenguaje-biblioteca-y-clr.md).

<a id="capitulo-02"></a>

## Capítulo 02 · crea y ejecuta un proyecto framework

**24 h:** Resultado 9; falta punto y coma provoca fallo de compilación, no ejecutar binario anterior.

**7 días:** Salida 13 tras el mensaje; compilar código nuevo y ejecutar su ensamblado.

**30 días:** Corregir sintaxis, comprobar compilación correcta y ejecutar desde misma carpeta de salida.

[Regresa al capítulo](../capitulos/02-crea-y-ejecuta-un-proyecto-framework.md).

<a id="capitulo-03"></a>

## Capítulo 03 · trabaja con texto fechas y cultura

**24 h:** Sol sin espacios exteriores; fecha depende del formato cultural, 2.50 o 2,50 expresa la misma magnitud.

**7 días:** Trim produce Luna; fecha/decimal son valores, representación varía con cultura.

**30 días:** Mantener tipo decimal y cultura de lectura explícita; no quitar coma como si fuera decoración.

[Regresa al capítulo](../capitulos/03-trabaja-con-texto-fechas-y-cultura.md).

<a id="capitulo-04"></a>

## Capítulo 04 · organiza datos con colecciones tipos y linq

**24 h:** Filtro <=5 deja [2,2,5], tres elementos; límite 1 deja 0. Ordenar conserva repetidos.

**7 días:** Orden [2,4,4], 3 elementos.

**30 días:** Ordenación no elimina duplicados; quitar operación que los descarta, comprobar 3 elementos.

[Regresa al capítulo](../capitulos/04-organiza-datos-con-colecciones-tipos-y-linq.md).

<a id="capitulo-05"></a>

## Capítulo 05 · entiende memoria gc y jit

**24 h:** Lista compartida queda [1,2] por alias; inicial null no cambia alias; independiente [9].

**7 días:** Alias e inicial comparten [2,7]; copia independiente [8]; una referencia restante mantiene objeto accesible.

**30 días:** Null corta una referencia; mientras exista alias el objeto es alcanzable; GC no tiene liberación inmediata garantizada.

[Regresa al capítulo](../capitulos/05-entiende-memoria-gc-y-jit.md).

<a id="capitulo-06"></a>

## Capítulo 06 · lee archivos rutas y zip

**24 h:** Extraído b.txt Tres; original b Dos y a Uno, ZIP no cambia sin nueva escritura.

**7 días:** Origen/ZIP sin cambios; a extraído modificado; b conserva B.

**30 días:** Separar salida de origen; verificar nombres/contenidos de copia y comparar originales antes/después.

[Regresa al capítulo](../capitulos/06-lee-archivos-rutas-y-zip.md).

<a id="capitulo-07"></a>

## Capítulo 07 · gestiona ajustes expresiones regulares y cache

**24 h:** 07 válido; 7 y A7 inválidos; al retirar clave válida de caché, ausencia no prueba formato inválido.

**7 días:** 10/01 válidos; A1/1 inválidos; ausencia de caché diferenciada.

**30 días:** Patrón debe exigir exactamente dos ASCII de inicio a fin; caché ausente puede reconstruirse desde origen.

[Regresa al capítulo](../capitulos/07-gestiona-ajustes-expresiones-regulares-y-cache.md).

<a id="capitulo-08"></a>

## Capítulo 08 · intercambia datos json y xml

**24 h:** JSON y XML recuperan Nombre, Cantidad 0 y Unidad bolsa si las tres son públicas y DataMember; sin DataMember de Unidad la propiedad no viaja en JSON, XML conserva la pública.

**7 días:** JSON conserva Nombre y Cantidad; XML incluye también Unidad pública. Contrasta los valores tras releer, no el orden del texto.

**30 días:** Añadir DataMember a Unidad si forma parte del contrato; contrastar ida y vuelta, no solo existencia del archivo.

[Regresa al capítulo](../capitulos/08-intercambia-datos-json-y-xml.md).

<a id="capitulo-09"></a>

## Capítulo 09 · Gestiona dependencias con NuGet

**24 h:** 1.0.0, no actualización.

**7 días:** La primera no es compatible, la segunda incumple versión; detener.

**30 días:** Proyecto original/destino, declaración de dependencias con versiones y origen aprobado, cadena indirecta y revisión; restauración/recompilación autorizadas y registro. Un ejecutable no basta.

[Regresa al capítulo](../capitulos/09-gestiona-dependencias-con-nuget.md).

<a id="capitulo-10"></a>

## Capítulo 10 · Consulta datos con ADO.NET parametrizado

**24 h:** 5 Tinta5; 6 ninguna.

**7 días:** Exacta 1 devuelve Papel1; mínima 1 devuelve las tres.

**30 días:** Papel una fila; Desconocido ninguna; usar WHERE Nombre = @nombre y cambiar solo valor. Si ignoras parámetro no hay filtro útil.

[Regresa al capítulo](../capitulos/10-consulta-datos-con-ado-net-parametrizado.md).

<a id="capitulo-11"></a>

## Capítulo 11 · Separa dependencias y diseño

**24 h:** 16 y 10 (misma cantidad 2).

**7 días:** 0 y 18; no reemplazar cero.

**30 días:** Resultado deseado 18 y no 8. Tras corregir 2 y 14; cambiar la composición, no Total.

[Regresa al capítulo](../capitulos/11-separa-dependencias-y-diseno.md).

<a id="capitulo-12"></a>

## Capítulo 12 · Diagnostica errores y prueba reglas

**24 h:** 1→1, 8→2, 9→excepción.

**7 días:** 5→2 cajas; total 14. Si precio cambia, regla de cajas permanece.

**30 días:** Revisa truncamiento cantidad/4; (cantidad+3)/4: 7→2, 8→2, 3→1.

[Regresa al capítulo](../capitulos/12-diagnostica-errores-y-prueba-reglas.md).

<a id="capitulo-13"></a>

## Capítulo 13 · Coordina tareas, hilos y progreso

- **24 h:** 2/4 y fallo, no éxito.
- **7 días:** Cálculo delegado si necesario, espera mediante await y etiqueta en interfaz.
- **30 días:** 0/0 y sin filas; nunca dividir entre cero.

<a id="capitulo-14"></a>

## Capítulo 14 · Usa HTTP y administra recursos

- **24 h:** 200 éxito HTTP sin aviso; 500 error HTTP.
- **7 días:** Cliente permanece durante las dos operaciones, ambas respuestas se liberan; dueño dispone cliente al finalizar.
- **30 días:** 299 puede mostrar aviso; 300 no, aunque tenga texto.

<a id="capitulo-15"></a>

## Capítulo 15 · Protege datos y gestiona secretos

- **24 h:** No: el LF añade 0A; requiere comprobar hash.
- **7 días:** Credencial a almacén protegido, PDF hash y comparación; no log de credencial.
- **30 días:** Coincidencia entre valores recibidos; no identidad del remitente. Obtén referencia autenticada antes de confiar.

[Regresa al capítulo](../capitulos/15-protege-datos-y-gestiona-secretos.md).

<a id="capitulo-16"></a>

## Capítulo 16 · Conoce interoperabilidad y extensibilidad

- **24 h:** No para carga en mismo proceso; revisar contrato y arquitectura.
- **7 días:** Int16; inspecciona tipo, no crea instancia.
- **30 días:** Ninguna: una sin procedencia, otra destino distinto; no forzar carga.

[Regresa al capítulo](../capitulos/16-conoce-interoperabilidad-y-extensibilidad.md).

<a id="capitulo-17"></a>

## Capítulo 17 · Prácticas fáciles

- **24 h:** No; destino distinto aunque lenguaje coincida.
- **7 días:** Lógica; se espera 8, añade 0 × 4.
- **30 días:** A  B conserva dos espacios; 0,00 y 0.00.

[Regresa al capítulo](../capitulos/17-practicas-faciles.md).

<a id="capitulo-18"></a>

## Capítulo 18 · Prácticas intermedias

- **24 h:** 1,4; original intacto.
- **7 días:** Rechazar, preservar originales y repetir en carpeta nueva cotejando ambos.
- **30 días:** A error sin total; B total 0. Mantener contrato que distingue presencia.

[Regresa al capítulo](../capitulos/18-practicas-intermedias.md).
