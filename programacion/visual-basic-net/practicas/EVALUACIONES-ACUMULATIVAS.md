# Evaluaciones acumulativas · Visual Basic .NET desde cero

[← Capítulos](../capitulos/README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Resuelve con un archivo o esquema propio, antes de abrir [criterios de rectificación](EVALUACIONES-RECTIFICACION.md). Combina los conceptos de cuatro capítulos; entrega casos ejecutados o predicciones claramente marcadas, un error diagnosticado y explicación de tus decisiones.

<a id="modulo-1"></a>

## Módulo 1

[Regresar al capítulo 04](../capitulos/04-decisiones-y-cortocircuito.md) · [Refuerzo desde 01](../capitulos/01-crea-tu-primer-programa.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-1) · [Continuación recomendada](../capitulos/05-fechas-listas-arreglos-y-enumeraciones.md).


**Preparación de cajas · capítulos 01–04**

En aplicación de consola, declara 19 unidades y capacidad 4 con Option Strict On. Calcula paquetes completos, residuo y promedio entre 19 y 6. Condiciona el reparto a capacidad positiva; prueba (unidades,capacidad)=(19,4),(0,4),(19,0),(-1,4) y (20,4). Rechaza entrada inválida antes de calcular. El caso 19 exige cuatro paquetes completos y resto no nulo, por lo que una división decimal o pérdida de resto no cumplen.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

<a id="modulo-2"></a>

## Módulo 2

[Regresar al capítulo 08](../capitulos/08-clases-y-encapsulacion.md) · [Refuerzo desde 05](../capitulos/05-fechas-listas-arreglos-y-enumeraciones.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación del módulo](EVALUACIONES-RECTIFICACION.md#modulo-2) · [Continuación recomendada](../capitulos/README.md).


**Preparación de turnos · capítulos 05–08**

Crea fecha 15 marzo 2027 (informa siguiente día), lista inicial Ana y Luis (añade Eva y muestra recuento), diccionario A=3, B=0 (consulta B y C con TryGetValue). Crea función para total cupos y un Sub ByRef que disminuye una cantidad positiva en uno, sin bajar de cero: prueba desde 2 y desde 0. Compara una variante ByVal desde 2. Usa clase Sala con límite de 4, dos instancias: peticiones 3,2,0,1 en primera, 1 en segunda; rechaza cantidad no positiva y exceso antes de mutar. Registra Boolean y estado por petición.

**Criterios:** todos los casos del enunciado, distinción de resultado esperado/real, una explicación de los símbolos o decisiones nuevos y una prueba tras modificar una condición. Registra ayuda (0–4 o solución). Si falla algún criterio esencial, repite después de 24 h con datos distintos.

Vuelve a resolver un caso del módulo en 7 días y uno nuevo en 30 días. No se declara dominio profesional o aprendizaje demostrado hasta evaluación real.

**Evaluación acumulativa:** utiliza la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) de 100 puntos; 80 es un umbral orientativo solo si se cumplen los requisitos esenciales. Registra autonomía formativa por separado (0–4) y entorno pendiente; una nota no reemplaza prueba independiente.

<a id="modulo-3"></a>

## Módulo 3

[Regresar al capítulo 12](../capitulos/12-acceso-seguro-a-datos.md) · [Refuerzo desde 09](../capitulos/09-genericos-y-linq.md) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3) · [Continuación: capítulo 13](../capitulos/13-windows-forms-y-wpf.md).

**Inventario de préstamos · capítulos 09–12.** Datos ficticios de existencias: Caja/0, Caja/3, Libro/5, Caja/3. Primero usando lista de Integer (0,3,5,3), filtra valores >=3 sin eliminar repetidos; registra el orden y valores. En una carpeta vacía módulo3, crea registro.txt con texto LISTA, registro.zip con la entrada de igual nombre; confirma ambas lecturas. Evalúa entrada de cantidad "3", "tres", "2147483648"; solo acepta entre 1 y 5 y informa triple; prueba también "1","5","6","0", siempre informa fin. En base de memoria preparada como en 12, sustituye los INSERT del ejemplo por `INSERT INTO inventario VALUES ('Caja',0),('Caja',3),('Libro',5),('Caja',3);`. Consulta por parámetro Caja, Libro y Nada; orden por saldo, informa filas y saldos sin cambiar tabla. Conserva el programa, las predicciones y la traza.
**Criterios esenciales:** preservar fuente y nombre interno del ZIP, validar sin resultado falso, incluir repetidos y límite exacto en filtro; cero no es ausencia, todas las consultas mantienen datos y enlazan parámetros. Comprueba que el total o conteo no oculta una omisión. Si no existe proveedor/SDK, registra modelo y ejecución pendiente. No consultes soluciones hasta intentar.

Aplica rúbrica común: 80/100 orientativo más todos los criterios esenciales. Registra autonomía 0–4, entorno, predicción y observación separada. Si necesitas ayuda, comienza por la sección pertinente del capítulo y registra el apoyo. Consulta rectificación después del intento y repite con datos nuevos.

### Ayuda del módulo 3 (solo tras intentar)

<details>
<summary>Pista 1</summary>

Qué operaciones solo leen y cuáles crean el archivo?

</details>

<details>
<summary>Pista 2</summary>

Qué casos tienen dos valores iguales, un dato de cero y otro ausente?

</details>

<details>
<summary>Pista 3</summary>

Registra en hojas separadas la traza de filtro, ZIP, Try y lectura; compara con los originales.

</details>

<details>
<summary>Pista 4</summary>

Para el contador usa While lector.Read(); conserva el marcador del capítulo 12 y el nombre de entrada ...

</details>

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

Cuenta los intervalos desde que completes el módulo y su evaluación acumulativa.

- 24 h: predice filtro >=2 de (1,2,2,3) y diferencia "2" de "x".
- 7 días: crea una copia nueva con texto SOL y ZIP sol.zip, luego consulta tabla ("Sol",0),("Sol",3),("Luna",1) por Sol y Nada.
- 30 días: una traza muestra solo una fila para Sala en tabla ("Sala",0),("Sala",2),("Otra",4). Diagnostica y comprueba que Nada devuelve cero filas.

[Rectifica después](EVALUACIONES-RECTIFICACION.md#recuperacion-3).

<a id="modulo-4"></a>

## Módulo 4 · Capítulos 13–15

[Regresar al capítulo 15](../capitulos/15-pruebas-mantenimiento-y-extensiones.md) · [Refuerzo desde 13](../capitulos/13-windows-forms-y-wpf.md) · [Rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-4) · [Continuación 16](../capitulos/16-practicas-faciles.md).

Una aplicación ficticia de recepción permite revisar entre 2 y 6 paquetes inclusive. Define la regla en una función Boolean. Prueba 1,2,4,6 y 7 con esperados independientes. En una ventana de ensayo, usa un cuadro de entrada y etiqueta como en 13; prueba también "x" y conserva un mensaje de rechazo que sustituya al de éxito anterior. Si la cantidad es válida, simula progreso mediante un botón y un Label, usando el método del 14 con total igual a la cantidad. Traza 4 paquetes, tanto sin fallo como con excepción de prueba antes de informar el avance 3. Separa progreso, resultado y reactivación del botón. Si no tienes entorno WinForms, entrega traza razonada y declara ejecución pendiente.

**Criterios esenciales:** incluye ambos límites y el interior; no convierte entrada inválida en éxito; conserva espera no bloqueante, informa fallo sin Terminado y restaura botón tanto en éxito como en fallo. Aplica la rúbrica de 100 puntos (80 orientativo con todos los criterios esenciales); conserva autonomía 0–4 y entorno por separado. Ayuda permitida: capítulos 13–15, pistas después del intento; no abras la rectificación hasta terminar la primera traza.

<details>
<summary>Pista 1</summary>

Una regla de aceptación no equivale a una ventana; prueba primero la función aislada.

</details>

<details>
<summary>Pista 2</summary>

Qué caso interior detecta una función que solo permite 2 y 6? Qué dato no se puede convertir?

</details>

<details>
<summary>Pista 3</summary>

Traza por separado etiqueta de resultado, avances lógicos y Enabled, incluyendo la excepción antes del tercer avance.

</details>

<details>
<summary>Pista 4</summary>

Esboza TryParse → comprobar ambos límites → Try/For/Await; reserva después un bloque separado de limpieza. Completa cada rama sin copiar la respuesta.

</details>

<a id="recuperacion-4"></a>

### Recuperación del módulo 4

Cuenta desde que completas el módulo y su evaluación.

- 24 h: límite 1–3, entradas 0,1,2,3,4,"x"; indica aceptación o rechazo.
- 7 días: simula 3 paquetes, fallo antes de informar avance 2; traza estado final.
- 30 días: botón habilitado solo dentro de Try; límite 3–5, prueba 2,3,4,5,6 y fallo en avance 4 de una cantidad válida de 5. Corrige limpieza sin emitir éxito falso.

[Rectifica después](EVALUACIONES-RECTIFICACION.md#recuperacion-4).

<a id="evaluacion-final"></a>

## Evaluación final de la ruta

[Volver al cierre](../capitulos/18-practicas-avanzadas.md) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Rectifica](EVALUACIONES-RECTIFICACION.md#evaluacion-final) · [Refuerzo](../capitulos/17-practicas-intermedias.md)

Dos cajas con capacidad 9, A pide 4,6,5,0; B pide 3,7,2. Entrega código con pruebas de estado anterior/posterior, saldo y Boolean por movimiento. Guarda informe de ambos saldos en carpeta desechable, destino primero ausente y luego existente con texto FIJO. No sobrescribas. Repite con capacidad 5: A pide 3,2,1; B pide 0,4. Criterios esenciales: rechazo conserva estado; igualdad válida, instancias independientes; destino protegido.

Intenta sin ayuda; anota predicciones, alternativa defectuosa y reparación, instrucciones y entorno. Se permite consultar capítulos; después del intento abre pistas o rectificación y registra ayuda. Usa la rúbrica de 100 puntos y 80 orientativo con todos los esenciales. Autonomía 0–4 y entorno se registran aparte.

**Recuperación final (24 h tras completar):** Capacidad 4, solicita 2,3,2; indica estado final. **7 días:** capacidad 6; dos cajas A: 2,5,4, B: 6,1. Verifica saldos.

**30 días:** capacidad 7, A: 4,4,3; B: 2,6. Destino informe.txt ya contiene CONSERVAR; demuestra diagnóstico de rechazo que modifica estado y protege archivo.

[Rectifica después](EVALUACIONES-RECTIFICACION.md#evaluacion-final).
