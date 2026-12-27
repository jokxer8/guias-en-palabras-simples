# Python · Evaluaciones acumulativas del piloto 3.0

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rúbrica](../../docs/educacion/RUBRICAS-DE-EVALUACION.md)

Después de estudiar el módulo, intenta resolver el encargo sin mirar la solución. Anota tu predicción, el resultado observado, las decisiones y la ayuda utilizada. Conserva tus propios archivos en una carpeta desechable y tus pruebas; no entregues datos reales. El objetivo aquí no es copiar un programa ni conseguir una puntuación por leer.

## Módulo A · Capítulos 01–04: entradas, cálculo y decisiones

Una cafetería escolar ficticia entrega fichas para una actividad; cada ficha cuesta 7 pesos. Solo acepta una cantidad entera entre 1 y 6 (supón entrada numérica). Pide la cantidad y muestra el importe si es válida, o un aviso distinto si es menor que 1 o mayor que 6.

Entrega un archivo, explica dónde se guarda y cómo se ejecuta, y una tabla de las entradas -1, 0, 1, 6, 7. Predice antes de ejecutar. Se acepta si los cinco casos respetan el intervalo sin mostrar totales inválidos. Explica cómo modificarías el precio sin cambiar la decisión. No se exige manejo de texto inválido todavía; se abordará en el 09.

## Módulo B · Capítulos 05–08: grupos, funciones y archivo

Una asociación ficticia necesita revisar bancos. Datos iniciales: lista de cantidades 3, 0, 5, 2 de cuatro salones. Los salones sin equipos no deben sumarse al número de salones activos; los demás se cuentan y se suman. Define una función que reciba la lista y devuelva ambos contadores. Genera un informe de dos líneas, guárdalo como texto UTF-8, vuelve a leerlo y comprueba contenido. Ensaya lista inicial, vacía y solo ceros; después reemplaza uno de los datos por otro valor positivo.

Entrega código, informe, salidas y explicación de por qué una lista vacía no produce un fallo. No uses documentos reales ni introduzcas librerías nuevas.

## Módulo C · Capítulos 09–12: validación y módulos

Un taller ficticio recibe un archivo CSV sin encabezado: `R1,4`, `R2,mal`, `R3,-1`, `R4,2`, `R5`. Escribe un módulo que decida si una fila contiene exactamente dos campos, un nombre no vacío y entero positivo. Un segundo archivo utiliza esa regla para contar aceptados/rechazados y sumar unidades, y guarda un JSON en un nombre nuevo sin sobreescribir ningún archivo existente. Trata archivo ausente o ilegible de manera distinta a archivo vacío. No incluyas los valores de datos originales en el informe, solo resultados agregados. Prueba entrada normal, vacía y ausente y una variante con comillas y coma dentro del nombre.

Entrega código modular, entradas ficticias, informes y explicación de cada rechazo. Se acepta si puedes demostrar que la entrada permanece intacta y que importar el módulo no ejecuta el informe.

## Módulo D · Capítulos 13–18: prueba y entrega reproducible

Cliente ficticio: una biblioteca recibe un CSV con encabezado `codigo,cantidad`. Cada registro debe tener dos campos, código no vacío y cantidad entera positiva. Para esta variante, **los códigos repetidos son pedidos válidos y se suman**; no descartes repetidos. Antes de programar decide cómo registrar rechazados por posición, sin totales parciales si falla la lectura. Define los estados 0, 1 y 2 como en el capítulo 18 y prueba encabezado sin filas, entrada correcta con dos registros de igual código, fila de cantidad inválida, fila estructuralmente incompleta, archivo ausente y codificación inválida. No edites el CSV.

Entrega dos archivos (regla y pruebas), tabla de predicciones sin respuestas previas, informe de la ejecución, limitaciones y una prueba de repetibilidad. Una regla heredada que elimine duplicados no satisface este contrato. Explica cómo tu prueba detecta una implementación antigua. No es una aplicación de producción.

## Registro de evaluación

| Módulo | Predicción / hipótesis | Entregable | Resultado y estado | Ayuda | Puntos /100 | Qué reforzar |
|---|---|---|---|---|---:|---|
| A | | | | | | |
| B | | | | | | |
| C | | | | | | |
| D | | | | | | |

Aplica los criterios esenciales y la rúbrica general. Si el resultado falla, identifica el requisito, registra el síntoma y prueba una causa a la vez. Repite en otro contexto en 24 h, 7 días y 30 días según tu ritmo. [Contrasta después de intentar](practicas/EVALUACIONES-RECTIFICACION.md). Los cuatro encargos tienen revisión documental. Se ejecutaron 27 procesos de sus soluciones y tres pruebas unitarias en Linux con Python 3.12.16; no cubren todos los casos ni acreditan aprendizaje. Observación pedagógica, Windows y macOS pendientes.
