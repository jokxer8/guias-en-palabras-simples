# Python · Evaluaciones acumulativas del piloto 3.0

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Después de estudiar el módulo, intenta resolver el encargo sin mirar la solución. Anota tu predicción, el resultado observado, las decisiones y la ayuda utilizada. Conserva tus propios archivos en una carpeta desechable y tus pruebas; no entregues datos reales. El objetivo aquí no es copiar un programa ni conseguir una puntuación por leer.

<a id="evaluacion-a"></a>

## Módulo A · Capítulos 01–04: entradas, cálculo y decisiones

Una cafetería escolar ficticia entrega fichas para una actividad; cada ficha cuesta 7 pesos. Solo acepta una cantidad entera entre 1 y 6 (supón entrada numérica). Pide la cantidad y muestra el importe si es válida, o un aviso distinto si es menor que 1 o mayor que 6.

Entrega un archivo, explica dónde se guarda y cómo se ejecuta, y una tabla de las entradas -1, 0, 1, 6, 7. Predice antes de ejecutar. Se acepta si los cinco casos respetan el intervalo sin mostrar totales inválidos. En una copia cambia solo >6 por >=6 y repite: el caso de seis debe detectar el problema. Después restaura la condición y vuelve a comprobar. Explica cómo modificarías el precio sin cambiar la decisión. No se exige manejo de texto inválido todavía; se abordará en el 09.

**Competencias y comprobación:** entradas enteras, límites inclusivos y tres decisiones. [Regresa al cierre del módulo](capitulos/04-toma-decisiones-con-if.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 04](capitulos/04-toma-decisiones-con-if.md); repite con un caso equivalente sin ayuda: escribe con precio 9 y rango 2–4; prueba 1,2,4,5. [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-a). [Continuar al siguiente módulo](capitulos/05-repite-instrucciones-con-for.md).

<a id="evaluacion-b"></a>

## Módulo B · Capítulos 05–08: grupos, funciones y archivo

Una asociación ficticia necesita revisar bancos. Datos iniciales: lista de cantidades 3, 0, 5, 2 de cuatro salones. Los salones sin equipos no deben sumarse al número de salones activos; los demás se cuentan y se suman. Define una función que reciba la lista y devuelva ambos contadores. Genera un informe de dos líneas, guárdalo como texto UTF-8, vuelve a leerlo y comprueba contenido. Ensaya lista inicial, vacía y solo ceros; después reemplaza la cantidad 5 por 7. Prueba además [0,2,0,2] para demostrar que cada salón activo cuenta, incluso con cantidades repetidas.

Entrega código, informe, salidas y explicación de por qué una lista vacía no produce un fallo. En una copia elimina la comprobación de positivo y comprueba que el caso con ceros detecte el error. Verifica primero los contadores y luego la relectura; una cifra correcta en pantalla no prueba que se guardó. No uses documentos reales ni introduzcas librerías nuevas.

**Competencias y comprobación:** contadores independientes, retorno de dos valores y texto persistente. [Regresa al cierre del módulo](capitulos/08-lee-y-escribe-archivos-de-texto.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 07](capitulos/07-organiza-datos-con-listas-y-diccionarios.md); repite con un caso equivalente sin ayuda: lista [0,2,6,0]; verifica también [] y [0]. [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-b). [Continuar al siguiente módulo](capitulos/09-entiende-los-errores-y-valida-entradas.md).

<a id="evaluacion-c"></a>

## Módulo C · Capítulos 09–12: validación y módulos

Un taller ficticio recibe un archivo de texto llamado taller.csv, sin encabezado y con una fila por línea: `R1,4`, `R2,mal`, `R3,-1`, `R4,2`, `R5`. Escribe un módulo que decida si una fila contiene exactamente dos campos, un nombre no vacío y entero positivo. Un segundo archivo utiliza esa regla para contar aceptados/rechazados y sumar unidades, y guarda un JSON en un nombre nuevo sin sobreescribir ningún archivo existente. Trata archivo ausente o ilegible de manera distinta a archivo vacío. No incluyas los valores de datos originales en el informe, solo resultados agregados. Prueba entrada normal, vacía y ausente; añade una variante con dos filas `"R, especial",3` y `   ,2`: la coma del nombre no crea otro campo y el nombre blanco debe rechazarse. Crea además un informe.json previo que contenga únicamente «conservar», ejecuta de nuevo y comprueba que ese contenido no cambia. Importa el módulo de reglas desde una terminal de prueba y confirma que no aparece un informe por ese solo hecho.

Entrega código modular, entradas ficticias, informes y explicación de cada rechazo. Se acepta si puedes demostrar que la entrada permanece intacta y que importar el módulo no ejecuta el informe.

**Competencias y comprobación:** lectura segura, campos, conversión, CSV/JSON y módulos sin efectos accidentales. [Regresa al cierre del módulo](capitulos/12-separa-un-programa-en-modulos.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 10](capitulos/10-lee-una-tabla-csv.md); repite con un caso equivalente sin ayuda: CSV A,1; B,0; C; D,3; conserva origen y genera informe nuevo. [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-c). [Continuar al siguiente módulo](capitulos/13-crea-un-entorno-de-practica-aislado.md).

<a id="evaluacion-d"></a>

## Módulo D · Capítulos 13–18: prueba y entrega reproducible

Cliente ficticio: una biblioteca recibe un CSV con encabezado `codigo,cantidad`. Cada registro debe tener dos campos, código no vacío y cantidad entera positiva. Para esta variante, **los códigos repetidos son pedidos válidos y se suman**; no descartes repetidos. Antes de programar decide cómo registrar rechazados por posición, sin totales parciales si falla la lectura. Define los estados 0, 1 y 2 como en el capítulo 18 y prueba encabezado sin filas, entrada correcta con dos registros de igual código, fila de cantidad inválida, fila estructuralmente incompleta, archivo ausente y codificación inválida. Agrega un archivo con encabezado incorrecto `id,cantidad` y, en una carpeta nueva, uno con una fila inicialmente válida seguida por comillas sin cierre. Ambos deben producir error de lectura/contrato sin totales parciales. No edites el CSV.

Entrega dos archivos (regla y pruebas), tabla de predicciones sin respuestas previas, informe de la ejecución, limitaciones y una prueba de repetibilidad. Una regla heredada que elimine duplicados no satisface este contrato. Explica cómo tu prueba detecta una implementación antigua. No es una aplicación de producción.

**Competencias y comprobación:** reglas, pruebas que detectan omisiones, estados y entrega reproducible. [Regresa al cierre del módulo](capitulos/18-practicas-avanzadas.md). [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Si tu solución no satisface la regla esencial, registra el fallo y repasa el [capítulo 18](capitulos/18-practicas-avanzadas.md); repite con un caso equivalente sin ayuda: CSV con encabezado y pedidos repetidos Q1,2 y Q1,4 más Q2,0 y Q3. [Rectificación de este módulo (después del intento)](practicas/EVALUACIONES-RECTIFICACION.md#evaluacion-d). [Retornar al índice](capitulos/README.md).

## Registro de evaluación

| Módulo | Predicción / hipótesis | Entregable | Resultado y estado | Ayuda | Puntos /100 | Qué reforzar |
|---|---|---|---|---|---:|---|
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |
| D | | | | | | |

Aplica los criterios esenciales y la rúbrica general. Si el resultado falla, identifica el requisito, registra el síntoma y prueba una causa a la vez. Recupera en 24 h, 7 días y 30 días las actividades con datos concretos de los capítulos. Usa escala de autonomía 0–4 por separado y registra entorno ausente como ejecución pendiente. [Contrasta después de intentar](practicas/EVALUACIONES-RECTIFICACION.md). Los cuatro encargos tienen revisión documental. Se ejecutaron 27 procesos de sus soluciones y tres pruebas unitarias en Linux con Python 3.12.16; no cubren todos los casos ni acreditan aprendizaje. Observación pedagógica, Windows y macOS pendientes.


**Verificación 3.1:** [verificador](practicas/verificar_evaluaciones_3_1.py) extrae directamente los bloques Python de las rectificaciones y de nuevos puentes. En Linux/Python 3.12.16 dio 56 comprobaciones correctas, que incluyen cuatro mutaciones deliberadamente incorrectas detectadas (frontera, contador de cero, nombre blanco y código repetido) y grupo de tres unitarias, relecturas y conservación de fuentes. No equivale a aprendizaje ni prueba todas las variantes de repaso.
