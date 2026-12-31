# 15 · Prácticas fáciles

[← Capítulo 14](14-sql-local-depuracion-y-seguridad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [16 · Prácticas intermedias](16-practicas-intermedias.md)

**Meta:** Construir macros de cálculo, texto y decisiones con hojas explícitas.

## Antes de empezar

Una libreta de pedidos ficticia contiene cantidad y precio. Queremos comprobar un cálculo sin alterar datos originales. Resuelve cada práctica en un libro nuevo, como en 01–04, y registra predicción y resultado antes de consultar claves.

**Preparación:** Crea un libro local de práctica .xlsm como en [01](01-crea-una-macro-de-practica-segura.md), hoja Ensayo, escribe sus datos y pega el ejemplo en un módulo del editor VBA. Cada reto usa una hoja nueva; no habilites macros de origen desconocido. Puedes trazar resultados en papel si no hay entorno.

## Las piezas que vas a usar

- [02](02-variables-y-funciones-sencillas.md): Dim declara variables, String es texto y Long entero; & concatena. [03](03-celdas-rangos-y-nombres.md): Range("A2").Value lee o escribe una celda. El texto entre comillas es la dirección. El punto selecciona una propiedad.
- [04](04-decisiones-y-arreglos.md): If/Else distingue casos, >= incluye igualdad. = asigna fuera de una condición, compara en If.
- ThisWorkbook identifica el libro donde vive la macro. Worksheets("Ensayo") identifica la hoja; Set guarda referencia. Utiliza solo la copia local que tú creaste, con celdas numéricas enteras en los datos numéricos de estos retos.

## Del problema al ejemplo

**Predice primero:** En hoja Ensayo con A2=3 y B2=7, predice C2. Qué pasa si A2 es 0?

<details>
<summary>Ejemplo guiado: abre después de anotar tus predicciones</summary>

![Leer A2 y B2 → Calcular importe → Guardar en C2](../assets/mapa-15.svg)

~~~vb
Option Explicit
Sub TotalEnsayo()
    Dim hoja As Worksheet
    Set hoja = ThisWorkbook.Worksheets("Ensayo")
    hoja.Range("C2").Value = hoja.Range("A2").Value * hoja.Range("B2").Value
End Sub
~~~

21; con A2=0 el resultado cambia a 0. Restaura 3. Si falla la referencia, comprueba que existe la hoja Ensayo en el libro de la macro; no uses ActiveSheet como arreglo. No borres celdas de entrada.

</details>

## Cuándo utilizarlo

Recupera las bases antes de recorrer tablas; no necesitas instalar complementos, abrir archivos ajenos o actualizar una base de datos.

## Tres retos independientes

Anota predicción, procedimiento, resultados, ayuda recibida y razón de tu decisión. Conserva el proyecto o la traza. No consultes la solución antes del intento ni declares ejecución si no tienes entorno.

| Reto | Situación y datos | Entregable y aceptación |
|---|---|---|
| Fácil | Hoja Etiqueta: A2="Nora", B2="T7"; segunda prueba "Luis","P1". Escribe C2 con formato nombre & " / " & código. | Macro y dos lecturas C2; A2:B2 intactas. |
| Intermedia | Hoja Caja: A2 unidades, B2 precio 9, cargo 4 solo si unidades positivas; prueba 0,1,3. C2 total. | Macro de tres casos; sin alterar A2/B2. |
| Difícil | Hoja Taller, A2 cantidad; B2 "Revisar" si cantidad <= 2; "Correcto" en otro caso. Datos enteros no negativos 0,1,2,3,6; se cambia A2 antes de cada ensayo. | Macro y cinco etiquetas; el resultado anterior se reemplaza incluso al pasar de 6 a 2. |

[Pistas progresivas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

## Recuperación individual

- **24 h:** Etiqueta Ana, F8 con formato de la práctica.
- **7 días:** Caja precio 8 cargo 2 con unidades 0,2,5.
- **30 días:** Taller límite 4, datos 3,4,5,0; contrasta <.

[Rectificación de los repasos, después de intentarlos](../practicas/15-rectifica-tu-solucion.md#repasos-individuales).

**Autonomía formativa (0–4):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno por separado.

**Comprobación:** revisión documental y contrapruebas de diseño; ejecución específica pendiente. Sin observación con estudiantes. Fuentes oficiales: [Referencia 1](https://learn.microsoft.com/en-us/office/vba/api/excel.range.value) · [Referencia 2](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/ifthenelse-statement).

[← Capítulo 14](14-sql-local-depuracion-y-seguridad.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente:** [16 · Prácticas intermedias](16-practicas-intermedias.md)
