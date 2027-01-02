# 18 · Prácticas intermedias

[← Capítulo 17](17-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [19 · Prácticas avanzadas →](19-practicas-avanzadas.md)

Una biblioteca desea emitir un listado filtrado, guardar una copia verificable y cambiar una fuente de precios sin tocar el cálculo. Resolverás tres situaciones distintas combinando colecciones, archivos, dependencias y pruebas. No hay que conectarse a una base real.

### Antes de continuar

**Requisitos:** 04–12: listas y LINQ, archivos y ZIP, dependencias explícitas, parámetros ADO.NET y diagnóstico. Traza los datos en papel si no hay entorno Framework 4.8 autorizado.

**Recupera sin mirar:** Qué diferencia hay entre filtrar una lista y cambiar la lista original?

## Las piezas que vas a usar

- Una consulta `Where` selecciona elementos que cumplen una condición; `OrderBy` ordena por clave (04). `ThenBy` añade un segundo criterio de ordenación solo cuando el primero empata; es una ampliación opcional del orden del capítulo 04. En papel basta con comparar ambas columnas en ese orden. Conserva los identificadores y cuenta los seleccionados, no solo los valores.
- `Path.Combine` une componentes de ruta; `File.ReadAllText` obtiene el contenido textual (06). Un ZIP no prueba recuperación hasta extraerlo en otra carpeta y cotejar contenido. Hazlo únicamente con archivos ficticios.
- Una interfaz define operaciones sin fijar qué objeto las realiza; sustituir una implementación conocida no debe cambiar la regla (11). En ADO.NET, la consulta se mantiene fija y el valor llega por parámetro (10); `@codigo` nombra un parámetro que recibe el código buscado, sin pegar el valor en el texto SQL; ausencia de fila no es precio cero. Si no hay precio, registra error y evita entregar un total falso (12).

## Del ejemplo a una hipótesis

**Predice primero:** Lista ficticia: Id 4 cantidad 6, Id 2 cantidad 6 e Id 8 cantidad 4; informe con cantidad ≥6 y empate por Id ascendente. Predice orden, cantidad de filas y lista original.

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

Se seleccionan dos filas con cantidad 6; el empate pone Id 2 antes de 4 y el original sigue 4, 2, 8. Con umbral 7 no se selecciona ninguna. Proyectar solo cantidad borraría identidad; usar > en vez de ≥ perdería ambos registros. Guarda el criterio y los resultados de los dos umbrales, no solo una captura.

</details>

![Filtra sin perder identidad → Coteja copia y original → Cambia fuente, conserva regla](../assets/mapa-18.svg)

### Cuándo usarlo

Al preparar cambios acotados en un sistema mantenido. No uses datos reales ni instales proveedores, y no confíes en capturas sin datos comparables.

### Prácticas independientes

Conserva tu predicción, decisión, datos y comprobación razonada. Resuelve cada caso sin consultar la clave; si tienes entorno autorizado, registra por separado versión, ejecución y salida. No uses producción.

#### 1 · Fácil — Informe de inventario

Filas (Id,cantidad) en orden de entrada: (9,5), (3,7), (2,5), (4,3), (6,8). Entrega para umbrales 5 y 9 una lista de Id con cantidad ≥ umbral; ordena cantidad ascendente y, si empatan, Id ascendente. Registra recuentos y lista original. No borres ni modifiques elementos.

**Aceptación:** Detecta igualdad, empate invertido, inferior/superior y conjunto vacío.

#### 2 · Intermedia — Diagnóstico de copia

Carpeta nueva de ensayo origen contiene A.txt con texto «Lápiz: 4» y B.txt con «Papel: 7», UTF-8 sin BOM ni salto final. ZIP fuera de origen; extracción separada contiene A.txt «Lápiz: 4», B.txt «Papel: 0». Un informe afirma que está recuperado porque hay dos archivos. Compara nombres y contenido y decide si aceptar; diseña reintento sin sobrescribir originales y verifica ambos archivos.

**Aceptación:** Detecta contenido incorrecto aunque coincidan nombres/cantidad; conserva original; no declara éxito parcial.

#### 3 · Difícil — Cambia proveedor y conserva regla

Regla: total = cantidad × precio, cantidad entera ≥0; si cantidad negativa o no hay fila de precio devuelve error sin total. Catálogo A: código P precio 4, Z precio 0; catálogo B: P precio 7, Z precio 0. X no existe en ambos. Diseña interfaz que devuelva una fila o indique ausencia, regla independiente del catálogo; traza P con cantidad 3 en A y B, Z cantidad 3, X cantidad 3, P cantidad 0 y P cantidad −1. Para catálogo SQL tabla Precio(Codigo,Valor) describe consulta fija con parámetro @codigo sin conectar a ningún servidor.

**Aceptación:** Diferencia precio ausente y cero, cantidad cero válida y negativa rechazada; cambio de fuente altera precio, no regla.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** Filas (4,3),(1,3),(5,1), umbral 3, empate Id ascendente.
- **7 días:** Dos archivos recuperados; uno contiene texto distinto aunque nombre igual: decisión.
- **30 días:** Fuente A sin fila para K, B precio 0 para K; cantidad 2. ¿Mismo resultado?

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-18).

[Pistas](../practicas/18-pistas.md) · [Rectifica tu solución](../practicas/18-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño con modelo independiente; ejecución específica de .NET Framework 4.8 y aprendizaje observado pendientes. [Evidencia y límites](../practicas/VALIDACION-2027-01-01.md).

Fuentes: [LINQ Where](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.where?view=netframework-4.8) · [Enumerable.ThenBy](https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.thenby?view=netframework-4.8) · [File.ReadAllText](https://learn.microsoft.com/en-us/dotnet/api/system.io.file.readalltext?view=netframework-4.8) · [Parámetros ADO.NET](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/configuring-parameters-and-parameter-data-types).

[← Capítulo 17](17-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [19 · Prácticas avanzadas →](19-practicas-avanzadas.md)
