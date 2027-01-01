# Rectifica las evaluaciones acumulativas

[Volver a las evaluaciones](EVALUACIONES.md)

Abre solo después de un intento propio. Las respuestas iniciales corresponden al caso original; consulta abajo las ampliaciones 3.1. Las respuestas son expectativas razonadas, no resultados de ejecuciones nuevas. Si la ruta no se pudo ejecutar, conserva pendiente la comprobación técnica.

## Módulo 1 · Etiquetas de una biblioteca
**Resolución del caso original:** A1+A2=11; Len("Libro 15")=8. Posiciones 1 y 3 suficientes, 2 requiere reposición, 0 inválida. Antes de acceder al arreglo comprueba posición, luego condición de cantidad. MsgBox solo muestra; contenidos mantienen 4 y 7.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.

## Módulo 2 · Revisión de solicitudes de taller
**Resolución del caso original:** Hoja aparte: última fila 4, dos códigos; filtrando Taller hay 3 visibles y 5 totales. 0 se rechaza en entrada manual y 5 se admite; no garantiza integridad por pegado. Dos T1 marcados para revisar, T2/T3 únicos y vacío separado. Retira filtro: reaparecen cinco filas; duplicados no se borran.

Si tu solución difiere, compara cada caso con el criterio del enunciado. Corrige el primer desvío y repite con datos distintos antes de pasar al siguiente módulo.


## Comprobaciones discriminantes y recuperación 3.1

<a id="modulo-1"></a>

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

La posición 4 y la 0 deben rechazarse antes del acceso; una prueba que omite ese control falla. "Libro15" tiene 7 caracteres frente a 8 de "Libro 15", por lo que cuenta espacios. Si usa > en vez de >=, cantidad 4 queda mal clasificada.

[Regresa al enunciado](EVALUACIONES.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

24 h: Código String conserva ceros; Long representa cantidad; comprobar límites antes de consultar posición 4.

7 días: suma 12, longitud 3, suficiente/suficiente/insuficiente; 0 inválida. 30 días: longitud 6, suma 11, el valor 5 debe ser suficiente; 4 inválida. Una comparación estricta confunde igualdad.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-1).

</details>

<a id="modulo-2"></a>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

Ahora hay seis filas, cuatro pendientes y grupo duplicado T1/t1 de tres miembros porque CountIf no distingue caso. T2/T4 únicos; vacío separado. Error de contar hasta primer hueco pierde A4; error de marcar solo segunda aparición pierde primera. Detecta > o límite superior mal puesto con 0,5,6. Conserva las seis filas.

[Regresa al enunciado](EVALUACIONES.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

24 h: Última fila 6, dos códigos; indicar libro/hoja explícitos no depende de ventana activa.

7 días: última fila 5, dos códigos, 3 visibles de 4, R1/r1 repetidos, vacío separado; 0/6 rechaza 1/5 admite. 30 días: recuento 2, última 6; B dos veces, vacío separado; retirar filtro recupera cinco.

[Regresa a las actividades](EVALUACIONES.md#recuperacion-2).

</details>

<a id="modulo-3"></a>

## Módulo 3

[Volver al enunciado](EVALUACIONES.md#modulo-3) · [Refuerzo](../capitulos/09-formato-condicional-y-rangos-combinados.md).

<details>
<summary>Resultado y diagnóstico del módulo</summary>

Resaltados 2,5,6,2 (0 no): >2 omitiría límites. 0→0, 2→8, 5→20, 6 rechazo, Cancelar no calcula; compara tipo de entrada. Azur 7, Verde 8, total 15; después Azur 12, Verde 8, total 20. Contar entregaría 3 y 2 y no representa sumas. Actualiza tras cambio; si no varía revisa origen y refresco. evidencia 5, cero 0, falta no encontrado, ruta de Feria.xlsm desde ThisWorkbook. Si usas valor 0 en ausencia, falla distinción. Repite con Azur 2,3, Verde 4 y añade nuevo Verde/0, verifica ampliación de origen sin borrar.

</details>

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

<details>
<summary>Rectificación de los repasos acumulativos</summary>

- 24 h: 2 y 3 resaltados; cero permitido, cancelar no calcula.
- 7 días: S4/T10 total14; después S4/T12 total16; s existe 1, t ausente.
- 30 días: R9/S5 total14 tras ampliar y refrescar; archivo vacío existe, ausente no.

</details>

<a id="modulo-4"></a>

## Módulo 4

[Volver a la evaluación](EVALUACIONES.md#modulo-4).

Libro devuelve 0 y 6, dos filas. D'Ana devuelve 1, una fila; Nada ninguna. El texto con apóstrofo se suministra mediante el parámetro ?; error de conexión no es resultado vacío. La nota correcta dice Libro: 2 coincidencias, no 6 stock. En enlace tardío Object evita una referencia de compilación a Word pero requiere aplicación presente; temprano Word.Application exige biblioteca referenciada. Usa CreateObject, documento nuevo y Close 0, Quit 0 únicamente propios; si falla creación de documento, doc es Nothing, pero app puede existir y se libera. No alteres origen ni cierres documentos ajenos. Reintenta con dos coincidencias iguales y una consulta ausente; compara también el fallo. Una alternativa válida separa consulta en función propia y presentación en otro procedimiento.

<a id="recuperacion-4"></a>

### Recuperación del módulo 4

- 24 h: Sol 0,2; dos filas, Nada cero filas. Nota «Sol: 2 coincidencias», solo temporal.
- 7 días: D'Hoja 0,3; dos filas parametrizadas, error distinto; cierra lector y conexión solo si existen y están abiertos.
- 30 días: Pan 0,5 (dos), Sal 7 (una), Ausente cero; conserva SQL con marcador y usa nueva instancia Word propia. No cerrar sesión ajena.

[Volver a recuperación](EVALUACIONES.md#recuperacion-4).

<a id="evaluacion-final"></a>

## Evaluación final

[Volver al encargo](EVALUACIONES.md#evaluacion-final) · [Cierre](../capitulos/17-practicas-avanzadas.md)

<details>
<summary>Contrasta después del intento</summary>

Antes Norte10, Sur7,total17; recuentos 3 y 2. Después Norte10, Sur12,total22; recuentos 3 y 3. Rango completo A2:A7/B2:B7 tras agregar; tabla dinámica fuente A1:B7, operación Suma. Gráfico debe mostrar 10 y 12. Una agregación Contar muestra 3 y 3 tras cambio; si Sur sigue 7 actualiza rango y tabla. Nunca elimina filas repetidas ni la de cero.

Recuperación: X=8,Y=4,total12; 2 y 1 filas.

7 días: A2,B4 antes, A10,B4 después; total6→14; recuentos A2→3,B2.

30 días: X4,Y10,total14; usa Suma y amplía origen al nuevo registro. No elimines X/2 repetido.

</details>
