# Rectificación de evaluaciones · .NET Framework desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. El primer apartado responde al caso original; las secciones de comprobaciones discriminantes responden a las ampliaciones 3.1. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

<details><summary>Revisión del caso Inventario en consola Windows</summary>

Texto Regla; fecha fija 2027-04-09; culturas pueden variar separador sin cambiar dato. Consulta [0,1], conteo 2. Evidencia de destino y build, no ejecución moderna equivalente.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>

<a id="modulo-2"></a>

## Módulo 2

<details><summary>Revisión del caso Intercambio de fichas</summary>

Alias observa los cambios, lista distinta no. Código válido depende del patrón elegido, inválido no entra, retirada no persiste. Lectura JSON/XML conserva miembros configurados; copia ZIP cotejada por contenido, no nombre. No borrar ni usar producción.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>


## Comprobaciones discriminantes y recuperación 3.1

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

Texto Regla; fecha 2027-04-09 en ambas culturas; 2.50/2,50. <3 produce 0,1 (2); <=3 produce 0,1,3 (3); <0 vacío. Una solución que ignora operador o cuenta lista original falla.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

24 h: Se conservan tres elementos (0,3,3); destino y runtime deben verificarse por separado.

7 días: Tiza, fecha fija, 0.00/0,00, selección 0,2,2 (3). 30 días: 4.50/4,50 mismo decimal; <3 0,1 (2), <=3 0,1,3 (3).

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

</details>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

Alias ve 2 fichas y lista independiente 0; AB válido, A y ab inválidos; retirada deja ausencia. Cantidad cero se conserva; Unidad se omite en JSON al quitar DataMember de clase DataContract, XML público puede conservarla. Dos formatos se leen y cotejan. Si ZIP existe el centinela sigue, elige destino nuevo. Detecta alias confundido como copia, patrón permisivo y campo perdido.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

24 h: Alias comparte referencia, copia independiente no; persistencia exige escribir y recuperar miembros, no solo conservar objeto.

7 días: alias 2, independiente 0; AA válida; caché ausente tras retirar; Silla/0/pieza recuperados. 30 días: restaura DataMember en copia y compara unidad/cero; elige ZIP nuevo, original intacto.

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

</details>

<a id="modulo-3"></a>

## Módulo 3

<details>
<summary>Rectificación del informe de almacén</summary>

Conserva P 1.2: origen aprobado y destino compatible declarado; P 2.0 se descarta, no se instala. Consulta SELECT Nombre, Cantidad FROM Material WHERE Cantidad >= @minimo ORDER BY Nombre. Parámetro Int; resultados 3: Cinta3, Tinta5; 5: Tinta5; 6: ninguna fila. La variante > pierde Cinta y Tinta respectivamente en los límites exactos. No confundir ausencia con cantidad cero. Corrige el comparador y repite límite 1: tres filas.

Pedido usa el objeto entregado; 2 × 3 = 6, 8 × 3 =24. Si ambos son 6, revisa constante u origen construido dentro de la regla. Sustituye origen, no Total; prueba precio 4 cantidad 2: 8.

Cajas: 0 y 9 excepción de argumento; 4→1, 5→2, 8→2. Variante >=8 rechaza 8; variante que usa cantidad/4 produce una caja para 5. Corrige comparación >8 y (cantidad+3)/4, manteniendo excepciones. Reintenta 1→1, 7→2. Cada prueba requiere una expectativa independiente; no aprobar solo por una línea «Pasa». Alternativas que dividan y usen residuo son válidas si cumplen todas las fronteras sin alterar regla de entrada.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-3).

</details>

<a id="recuperacion-3"></a>

<details>
<summary>Módulo 3 · Rectificación de recuperación</summary>

24 h: totales 10 y 18 sin cambiar Pedido; Cajas(8)→2. 7 días: mínimo 1 Cinta3,Papel1,Tinta5; mínimo 4 Tinta5; 5 piezas necesitan dos cajas, precio 3 cuesta 6. 30 días: P 2.0 incompatible según ficha, conservar 1.2; mínimo 6 debe dar ninguna fila, revisar WHERE y valor; Cajas(3)→1, revisar redondeo. Tras reparación prueba mínimo 3, cantidad 8 y 9.

[Regresa a la recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperacion-3).

</details>

<a id="modulo-4"></a>

## Módulo 4

<details>
<summary>Rectificación del monitor</summary>

A sola completa; 1/3 y fallo, C no revisada; espera con await y conserva error. A HTTP muestra aviso; B éxito sin aviso, C error/no éxito 2xx, D fallo transporte sin código. >=200 acepta 300, ignorar contenido acepta 299 vacío; corrige rango y texto, repite 204 vacío y 299 con texto. Tres respuestas A/B/C se liberan en su ámbito; cliente permanece reutilizable, en D no hubo respuesta utilizable.

abc coincide con referencia, abd no aunque longitud sea igual. SHA-256 de abc empieza BA7816BF; la huella no cifra ni acredita origen si no hay referencia autenticada. Contraseña requiere verificador especializado con sal; credencial recuperable requiere almacén protegido. Repite abc con LF, cambia huella. No log de valores.

Solo A candidata aún sin ejecución confirmada. B destino distinto; C arquitecturas no coinciden; D procedencia sin verificar. typeof(int).Name es Int32, no ejecuta lógica de la instancia. Si una variante admite todo x64, aceptaría B/D; corrige verificación conjunta. Repite A con x86 y referencia x64; rechaza mientras no se aclare compatibilidad. Alternativa lista cerrada de implementaciones aprobadas. Registra evidencia y ayuda.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-4).

</details>

<a id="recuperacion-4"></a>

<details>
<summary>Módulo 4 · Rectificación de recuperación</summary>

24 h: 1/2 y fallo; HTTP 204 válido, no aviso. 7 días: 200 con texto muestra, 500 no; liberar respuestas, conservar cliente; huella autenticada compara, credencial se protege recuperable. 30 días: no cargar COM x86 en mismo proceso x64 ni componente de procedencia desconocida; 300 fuera de éxito; no registrar contraseña; verifica fichas, límites con 299/300 y registro con marcador ficticio.

[Regresa a la recuperación](EVALUACIONES-ACUMULATIVAS.md#recuperacion-4).

</details>
