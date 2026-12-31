# 13 · Archivos, agrupación y datos grandes

[← Capítulo 12](12-fourier-y-ecuaciones-diferenciales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 14 · Objetos, interfaces, MEX y puertos](14-objetos-interfaces-mex-y-puertos.md)

**Meta:** Leer filas, sumar por grupo y distinguir tamaño de datos del número de grupos.

### Antes de continuar

Retoma [índices](02-variables-matrices-e-indices.md), [máscaras](06-conjuntos-y-logica.md) y [vectorización](07-vectorizacion.md). Usa una carpeta nueva de práctica y, si está disponible, MATLAB; no uses documentos personales. Sin MATLAB puedes construir las sumas a mano.

## Antes de escribir

Una biblioteca presta libros de dos salas; una fila representa un préstamo, no una sala. El CSV guarda texto separado por comas: la primera línea nombra columnas, las demás contienen valores. Crea un archivo de texto llamado `prestamos.csv` en la carpeta actual de MATLAB (desde el editor guarda como texto plano). No incluyas las marcas del bloque.

~~~csv
Sala,Cantidad
A,2
B,7
A,4
~~~

`readtable("prestamos.csv","TextType","string")` lee el archivo como tabla: columnas con nombre y tipos; la opción indica que el texto se lea como cadenas (string). El punto en `T.Cantidad` accede a la columna, `==` compara cada sala, los paréntesis seleccionan las filas verdaderas, `sum` suma esos valores. `height(T)` cuenta filas. `groupsummary(T,"Sala","sum","Cantidad")` crea una tabla por grupo con número de filas y suma. La suma y el número de filas son magnitudes diferentes. Usa etiquetas al comparar, no presupongas el orden de salida.

**Por qué y para qué:** leer y agrupar evita reescribir registros manualmente y conserva la unidad de cada fila. Si una tabla no cabe en memoria, un datastore permite leer por partes; no es necesario para este laboratorio. Un promedio es la suma dividida por el número de observaciones. No sumes ni promedies directamente los promedios de fragmentos de tamaños diferentes: conserva total y cantidad de filas por grupo. Verifica encabezados, tipo, ausencia de datos y unidades antes de aceptar resultados.

## Del ejemplo a una hipótesis

**Predice primero:** ¿Cuántos registros pertenecen a A, cuánto suman y cuántas filas tiene toda la tabla?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
T = readtable("prestamos.csv","TextType","string");
disp(height(T))
disp(sum(T.Cantidad(T.Sala == "A")))
G = groupsummary(T,"Sala","sum","Cantidad");
disp(G)
~~~

Hay 3 filas; A suma 6 en dos filas y B suma 7 en una. Cambia únicamente la última cantidad de A a 0: A suma 2 pero conserva dos filas. Si devuelve 4 en el primer caso, probablemente se tomó el último valor en vez de sumar. Si falla el nombre de columna revisa la primera línea y verifica la carpeta antes de cambiar el cálculo. Restaura 4 y compara. Elige tabla cuando tienes columnas de distinto tipo y datos que caben en memoria; usa lectura por lotes cuando no caben, sin alterar el original.

![Archivos, agrupación y datos grandes: Archivo — Filas con nombre · Agrupar — Suma por etiqueta · Control — Filas y total](../assets/mapa-13.svg)

</details>

### Prácticas independientes

Anota predicción antes de consultar ayuda; entrega una traza con datos, decisiones, pruebas y limitaciones.

#### 1 · Fácil

Crea un CSV con encabezado Sala,Cantidad y filas C,3; D,8; C,5. Importa, cuenta filas y suma por sala.

**Aceptación:** Entrega las dos sumas y cantidades de filas, no el último registro.

#### 2 · Intermedia

Crea el mismo encabezado con P,0; Q,6; P,9; Q,2. Contrasta suma y count de cada grupo; cambia P,9 por P,3 y repite.

**Aceptación:** Conserva el cero como registro; reporta cambios únicamente donde corresponde.

#### 3 · Difícil

Datos de dos lotes: lote 1 R,2; R,8; S,6. Lote 2 R,5; S,4; S,2. Calcula totales, cantidad y promedio por grupo al unir ambos, sin promediar promedios. No es necesario ejecutar datastore.

**Aceptación:** Explica qué dos cifras conservar, compara sumas y medias globales y contrasta la media de R si el segundo lote agrega R,0.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica un defecto que tus datos detectan y cómo restauraste la condición.
- 24 h: filas A,5; B,9; A,1; traza suma y conteo de A.
- 7 días: tabla L,4; L,0; M,4; diferencia entre suma y número de filas.
- 30 días: lote Z,2; Z,6 y segundo lote Z,10; ¿qué datos guardas para calcular promedio?

[Ver pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Módulo 4:** al terminar 15, accede a la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4). Resuelve tus repasos individuales desde ahora; el reloj del módulo comienza al cerrarlo.

**Comprobación editorial 3.2:** consulta [evidencia de la tanda](../VALIDACION-2026-12-30.md) para distinguir diseño, pruebas y límites; validación con estudiantes pendiente.

Fuentes: [readtable](https://www.mathworks.com/help/matlab/ref/readtable.html) · [groupsummary](https://www.mathworks.com/help/matlab/ref/double.groupsummary.html) · [datastore](https://www.mathworks.com/help/matlab/ref/datastore.html).

[← Capítulo 12](12-fourier-y-ecuaciones-diferenciales.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 14 · Objetos, interfaces, MEX y puertos](14-objetos-interfaces-mex-y-puertos.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
