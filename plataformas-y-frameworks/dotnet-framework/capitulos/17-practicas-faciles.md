# 17 · Prácticas fáciles

[← Capítulo 16](16-conoce-interoperabilidad-y-extensibilidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 18 →](18-practicas-intermedias.md)

Un taller recibe un proyecto antiguo y necesita identificar qué contiene, comprobar que se puede ejecutar y presentar datos sin cambiar su significado. Hoy reunirás lo aprendido en los capítulos 01–03: no hay que instalar nada para elaborar la ficha de diagnóstico.

### Antes de continuar

**Requisitos:** 01–03: destino, compilación, variables, texto y cultura. Puedes resolver los tres retos en papel; solo usa Windows con Framework 4.8 si ya tienes el entorno del capítulo 02.

**Recupera sin mirar:** Qué diferencia hay entre C#, el CLR y la biblioteca de clases?

## Las piezas que vas a usar

- El destino del proyecto describe la plataforma para la que se compila; la versión del lenguaje no sustituye al destino (01–02). El CLR ejecuta el código administrado y la biblioteca ofrece operaciones que reutilizamos.
- Un error de compilación impide crear un ejecutable nuevo; una ejecución puede fallar después de compilar. Una consola abierta no demuestra que el resultado sea correcto.
- `Trim()` elimina espacios en los extremos, no los interiores. Un decimal, una fecha y su representación son cosas diferentes: `ToString("yyyy-MM-dd", CultureInfo.InvariantCulture)` genera texto de intercambio, donde yyyy es año, MM mes y dd día (03). Para precios, la cultura es-ES usa coma y en-US punto decimal.

## Del ejemplo a una hipótesis

**Predice primero:** Una ficha dice «.NET 8» y el archivo está escrito en C#. ¿Es ya un proyecto Framework 4.8? Si el precio es 12.50, ¿la coma decimal cambia su valor?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

No; compartir C# no asegura compatibilidad de destino. 12.50 mostrado con dos decimales es 12,50 en es-ES y 12.50 en en-US: sigue siendo 12 unidades y media. «  Sala Norte  » pasa a «Sala Norte», manteniendo el espacio entre palabras. En una ficha de verificación anota destino declarado, salida y valor original por separado. Cambia el precio a cero: los formatos pueden diferir sin inventar otro precio.

</details>

![Identifica el destino → Distingue fallo y salida → Presenta valores sin alterarlos](../assets/mapa-17.svg)

### Cuándo usarlo

Al heredar aplicaciones o revisar un informe antes de cambiar código. No atribuyas una compilación a la simple lectura del proyecto.

### Prácticas independientes

Conserva tu predicción, decisión, datos y comprobación razonada. Resuelve cada caso sin consultar la clave; si tienes entorno autorizado, registra por separado versión, ejecución y salida. No uses producción.

#### 1 · Fácil — Clasifica dos fichas

A: código C#, destino .NET Framework 4.8, referencia System. B: código C#, destino .NET 8, referencia System. Se pide identificar candidatos para mantener un programa Framework 4.8. Clasifica cada ficha y explica el papel de C#, CLR y biblioteca. No declares que el programa compiló.

**Aceptación:** Distingue ambas plataformas aunque coincidan lenguaje y nombre de biblioteca.

#### 2 · Intermedia — Lee tres incidentes

Registro A: compilación falla por falta de punto y coma; no se abre el ejecutable recién compilado. B: compilación correcta, ejecución termina con excepción antes de mostrar total. C: compilación y ejecución correctas, para la regla 3 × 4 se muestra 11. Clasifica fase y evidencia faltante, y propone un cambio o prueba de cada uno.

**Aceptación:** Distingue fallo de compilación, ejecución y lógica; no confunde ausencia de error con exactitud.

#### 3 · Difícil — Ficha de salida estable

Datos ficticios: etiqueta «  Kit escolar  », fecha 4 de enero de 2027, precio decimal 15.25. Otro registro: «  Kit  básico  » (dos espacios interiores), misma fecha, precio cero. Presenta etiqueta limpia, fecha yyyy-MM-dd y precio con dos decimales en es-ES y en-US. Conserva decimal y explica por qué no sustituir todas las comas de cualquier texto.

**Aceptación:** Coinciden fecha y valor; conserva espacios interiores y cero; distingue texto de dato.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** Ficha C# destino .NET 8; ¿cumple Framework 4.8?
- **7 días:** Compila y muestra 6 para 2 × 4: identifica fase y caso de contraste.
- **30 días:** Etiqueta «  A  B  », decimal cero: limpia y representa con dos decimales en ambas culturas.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-17).

[Pistas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño con modelo independiente; ejecución específica de .NET Framework 4.8 y aprendizaje observado pendientes. [Evidencia y límites](../practicas/VALIDACION-2027-01-01.md).

Fuentes: [Plataforma](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview) · [Formato DateTime](https://learn.microsoft.com/en-us/dotnet/api/system.datetime.tostring?view=netframework-4.8).

[← Capítulo 16](16-conoce-interoperabilidad-y-extensibilidad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 18 →](18-practicas-intermedias.md)
