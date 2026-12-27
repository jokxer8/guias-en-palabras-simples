# Python · Evaluaciones acumulativas del piloto

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Después de estudiar el módulo, intenta resolver el encargo sin mirar la solución. Anota tu predicción, el resultado observado, las decisiones y la ayuda utilizada. Conserva tus propios archivos en una carpeta desechable y tus pruebas; no entregues datos reales. El objetivo aquí no es copiar un programa ni conseguir una puntuación por leer.

<a id="evaluacion-a"></a>

## Módulo A · Capítulos 01–04: entradas, cálculo y decisiones

Una cafetería escolar ficticia entrega fichas para una actividad; cada ficha cuesta 7 pesos. Solo acepta una cantidad entera entre 1 y 6 (supón entrada numérica). Pide la cantidad y muestra el importe si es válida, o un aviso distinto si es menor que 1 o mayor que 6.

Entrega un archivo, explica dónde se guarda y cómo se ejecuta, y una tabla de las entradas -1, 0, 1, 3, 6, 7. Predice antes de ejecutar. Se acepta si los seis casos respetan el intervalo sin mostrar totales inválidos. En una copia introduce un error razonable de límite y otro que acepte únicamente los extremos válidos. Explica qué entradas discriminan cada error, restaura la regla y vuelve a comprobar. Explica cómo modificarías el precio sin cambiar la decisión. No se exige manejo de texto inválido todavía; se abordará en el 09.

**Competencias y comprobación:** entradas enteras, límites inclusivos y tres decisiones. [Regresa al cierre del módulo](capitulos/04-toma-decisiones-con-if.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 04](capitulos/04-toma-decisiones-con-if.md); repite con un caso equivalente sin ayuda: escribe con precio 9 y rango 2–4; prueba 1, 2, 3, 4, 5. [Pistas progresivas (solo si las necesitas)](practicas/EVALUACIONES-PISTAS.md#evaluacion-a). [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-a). [Continuar al siguiente módulo](capitulos/05-repite-instrucciones-con-for.md).

<a id="evaluacion-b"></a>

## Módulo B · Capítulos 05–08: grupos, funciones y archivo

Una asociación ficticia necesita revisar bancos. Datos iniciales: lista de cantidades 3, 0, 5, 2 de cuatro salones. Los salones sin equipos no deben sumarse al número de salones activos; los demás se cuentan y se suman. Define una función que reciba la lista y devuelva ambos contadores. Genera un informe de dos líneas, guárdalo como texto UTF-8, vuelve a leerlo y comprueba contenido. Ensaya lista inicial, vacía y solo ceros; después reemplaza la cantidad 5 por 7. Prueba además [0,2,0,2] para demostrar que cada salón activo cuenta, incluso con cantidades repetidas.

Entrega código, informe, salidas y explicación de por qué una lista vacía no produce un fallo. En una copia introduce un error en el conteo de salones activos y determina cuáles de tus casos distinguen el resultado correcto del incorrecto. Restaura el programa y verifica otra vez. Verifica primero los contadores y luego la relectura; una cifra correcta en pantalla no prueba que se guardó. No uses documentos reales ni introduzcas librerías nuevas.

**Competencias y comprobación:** contadores independientes, retorno de dos valores y texto persistente. [Regresa al cierre del módulo](capitulos/08-lee-y-escribe-archivos-de-texto.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 07](capitulos/07-organiza-datos-con-listas-y-diccionarios.md); repite con un caso equivalente sin ayuda: lista [0,2,6,0]; verifica también [] y [0]. [Pistas progresivas (solo si las necesitas)](practicas/EVALUACIONES-PISTAS.md#evaluacion-b). [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-b). [Continuar al siguiente módulo](capitulos/09-entiende-los-errores-y-valida-entradas.md).

<a id="evaluacion-c"></a>

## Módulo C · Capítulos 09–12: validación y módulos

Un taller ficticio recibe un archivo de texto llamado taller.csv, sin encabezado y con una fila por línea: `R1,4`, `R2,mal`, `R3,-1`, `R4,2`, `R5`. Escribe un módulo que decida si una fila contiene exactamente dos campos, un nombre no vacío y entero positivo. Un segundo archivo utiliza esa regla para contar aceptados/rechazados y sumar unidades, y guarda un JSON en un nombre nuevo sin sobreescribir ningún archivo existente. Trata archivo ausente o ilegible de manera distinta a archivo vacío. No incluyas los valores de datos originales en el informe, solo resultados agregados. Prueba entrada normal, vacía y ausente; añade una variante con dos filas `"R, especial",3` y `   ,2`: aplica el contrato de campos y nombre no vacío, y registra tu predicción. Crea además un informe.json previo que contenga únicamente «conservar», ejecuta de nuevo y compara el contenido antes y después. En una carpeta limpia importa el módulo de reglas desde una terminal de prueba y observa si se crea algún informe sin invocar el programa principal.

Entrega código modular, entradas ficticias, informes y explicación de cada rechazo. Se acepta si puedes demostrar que la entrada permanece intacta y que importar el módulo no ejecuta el informe.

**Competencias y comprobación:** lectura segura, campos, conversión, CSV/JSON y módulos sin efectos accidentales. [Regresa al cierre del módulo](capitulos/12-separa-un-programa-en-modulos.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 10](capitulos/10-lee-una-tabla-csv.md); repite con un caso equivalente sin ayuda: CSV A,1; B,0; C; D,3; conserva origen y genera informe nuevo. [Pistas progresivas (solo si las necesitas)](practicas/EVALUACIONES-PISTAS.md#evaluacion-c). [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-c). [Continuar al siguiente módulo](capitulos/13-crea-un-entorno-de-practica-aislado.md).

<a id="evaluacion-d"></a>

## Módulo D · Capítulos 13–18: prueba y entrega reproducible

Cliente ficticio: una biblioteca recibe un CSV con encabezado exacto `codigo,cantidad`. Cada registro debe tener exactamente dos campos, código no vacío después de quitar espacios de los extremos y cantidad entera positiva. Para esta variante, **los códigos repetidos son pedidos válidos y se suman**. Registra solo el primer motivo por fila, en orden: estructura, codigo, cantidad. Cuenta los registros CSV desde el encabezado (registro 1), no las líneas físicas cuando haya campos de varias líneas.

Utiliza las claves `validas`, `invalidas`, `total` y `errores` del capítulo 18; cada error contiene `registro` y `motivo`. La función debe devolver el informe únicamente si la lectura termina y el encabezado cumple el contrato. El programa completo devuelve estado 0 cuando hay datos y todos son válidos; 1 si hay rechazos o el archivo tiene solo encabezado; 2 si la lectura o el encabezado impiden revisar el archivo. En estado 2 emite solo un objeto JSON con clave `error` y el mensaje «No pude verificar el CSV», sin totales parciales. No edites el CSV.

### Datos que permiten comprobar la regla

En una carpeta de práctica nueva, prepara un archivo `inventario.csv` diferente para cada caso. Cada fragmento de la columna «Registros de datos» va **debajo del encabezado** `codigo,cantidad`, en líneas separadas (la barra inclinada entre registros indica aquí cambio de línea, no se escribe en el CSV). Solo los casos que lo indican cambian el encabezado. Anota cantidad de válidas, inválidas, total, posición/motivo y estado antes de ejecutar. No consultes la respuesta hasta haber intentado resolver.

| Caso | Registros de datos o preparación | Qué aspecto examino |
|---|---|---|
| Repetidos | A01,2 / A01,3 | Contrato nuevo de pedidos válidos |
| Código vacío | A,3 / ,4 | Código ausente y mezcla |
| Código con espacios | A,3 / `   ,4` (tres espacios antes de la coma) | Normalización |
| Cantidades | B,-1 / C,0 / D,2.5 / E,mal | Entero positivo y conversión |
| Forma | F / G,2,extra | Dos campos exactos |
| Mixto | H,2 / H,5 / ,3 / I,0 / J / K,1,extra | Combinación de reglas |
| Solo encabezado | Ningún dato | Ausencia de pedidos |
| Encabezado incorrecto | `id,cantidad` y A,2 | Contrato de lectura |
| Archivo vacío | Archivo existente de cero bytes, sin encabezado | Ausencia de encabezado |
| Archivo ausente | No crees el CSV en una carpeta nueva | Acceso |
| CSV truncado | A,2 / `"B,3` (sin cerrar comillas) | Error después de un dato válido |
| UTF-8 inválido | A,2 y una secuencia de bytes inválida después | Decodificación |
| UTF-8 tardío | Muchas filas válidas y un byte inválido al final (preparación inferior) | Ausencia de totales parciales |

En las filas anteriores, cada `/` visual separa registros; escribe cada registro en su propia línea, sin la barra ni los espacios que la rodean. Para crear **solo** la entrada UTF-8 inválida, emplea este pequeño preparador auxiliar en una carpeta nueva que no tenga aún `inventario.csv`. `b"…"` representa bytes, no texto Python; `\n` marca un salto de línea, `bytes([255])` crea un byte que no puede aparecer solo en UTF-8; `+` une los dos fragmentos de bytes. `"xb"` crea un archivo binario nuevo y falla si ya existe. Es material preparado para comprobar un error de lectura, no sintaxis que se exija dominar en esta evaluación.

~~~python
with open("inventario.csv", "xb") as archivo:
    archivo.write(b"codigo,cantidad\nA,2\n" + bytes([255]))
~~~

Para el caso tardío, usa otra carpeta nueva y sustituye solo la instrucción de escritura por `archivo.write(b"codigo,cantidad\n" + b"R,1\n" * 4096 + bytes([255]))`. El asterisco repite 4096 veces la fila de bytes (como repetición de texto) para que el fallo llegue después de suficientes datos válidos. Las dos preparaciones usan archivos de práctica desechables.

La prueba unitaria comprueba la función `revisar` en memoria con `StringIO` y expectativas calculadas por ti. La prueba de integración ejecuta el programa principal con un **archivo físico** y coteja el JSON íntegro, el estado del proceso y el CSV antes y después. Puedes realizarla desde la terminal como en el capítulo 18; no es obligatorio escribir un lanzador automatizado.

Entrega `verificador.py`, `test_verificador.py`, los CSV ficticios, tabla de predicciones, resultados y estados, y dos ejecuciones consecutivas del caso mixto con informe idéntico y archivos intactos. Introduce en copias independientes defectos razonables: omitir la validación de código, interpretar como éxito un informe mixto y conservar la antigua regla de duplicados. Identifica cuál de tus pruebas falla por cada defecto. Restáuralos y prueba nuevamente. Registra el razonamiento, limitaciones y repetibilidad. No es una aplicación de producción.

**Competencias y comprobación:** reglas, pruebas que detectan omisiones, estados y entrega reproducible. [Regresa al cierre del módulo](capitulos/18-practicas-avanzadas.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 18](capitulos/18-practicas-avanzadas.md); repite con un caso equivalente sin ayuda: CSV con encabezado y pedidos repetidos Q1,2 y Q1,4 más Q2,0 y Q3. [Pistas progresivas (solo si las necesitas)](practicas/EVALUACIONES-PISTAS.md#evaluacion-d). [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-d). [Retornar al índice](capitulos/README.md).

## Registro de evaluación

| Módulo | Predicción / hipótesis | Entregable | Resultado y estado | Ayuda | Puntos /100 | Qué reforzar |
|---|---|---|---|---|---:|---|
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |
| D | | | | | | |

Aplica los criterios esenciales y la rúbrica general. Si el resultado falla, identifica el requisito, registra el síntoma y prueba una causa a la vez. Recupera en 24 h, 7 días y 30 días las actividades con datos concretos de los capítulos. Usa escala de autonomía 0–4 por separado y registra entorno ausente como ejecución pendiente. [Contrasta después de intentar](practicas/EVALUACIONES-RECTIFICACION.md). Los cuatro encargos tienen revisión documental. [Consulta las evidencias técnicas tras el intento](practicas/EVALUACIONES-RECTIFICACION.md#validacion-tecnica); observar soluciones o pruebas no equivale a demostrar aprendizaje. Observación pedagógica, Windows y macOS pendientes.
