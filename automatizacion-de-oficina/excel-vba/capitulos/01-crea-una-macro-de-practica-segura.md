# 01 · Crea una macro de práctica segura

[Preparación inicial: lectura o laboratorio](../PREPARA-TU-ENTORNO.md)

[← Portada](../README.md)

**Meta:** Guardar un libro de prueba que admite macros, reconocer el editor VBA y mostrar un aviso.

## Antes de empezar: observa y anticipa

Usa Excel de escritorio para Windows y una copia propia .xlsm sin información real. No habilites macros ajenas ni modifiques configuración de seguridad; Excel web no ejecuta VBA.

Antes de conocer la herramienta, piensa en una situación cotidiana: Un procedimiento agrupa instrucciones dentro de un libro de práctica. No necesitas recordar ninguna lección técnica previa. Escribe qué sabes y qué preguntas tienes.

**Piezas que necesitas reconocer.** Sub abre procedimiento y End Sub lo cierra; MsgBox muestra mensaje, comillas delimitan texto; F5 ejecuta desde editor. .xlsm conserva macro; solo libro propio y nunca habilites macros desconocidas.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Antes de escribir

Imagina que revisas una lista de asistencia en Excel y quieres mostrar un aviso antes de comenzar una tarea. En vez de repetir acciones a mano, una **macro** agrupa instrucciones que Excel puede ejecutar. Aquí no vamos a cambiar ninguna celda, ni leer documentos reales.

**VBA (Visual Basic para Aplicaciones)** es el lenguaje integrado en aplicaciones de Office. Excel tiene un editor VBA dentro de su aplicación de escritorio. No es Visual Basic .NET ni requiere instalar .NET para ejecutar estas macros. Excel para la web no ejecuta macros VBA.

### Las piezas que vas a usar

- `.xlsm` es la extensión de un libro habilitado para almacenar macros. Un archivo `.xlsx` convencional no guarda código VBA.
- `Sub Saludo()` empieza un procedimiento llamado Saludo. `Sub` señala que el procedimiento realiza acciones sin devolver un valor. Los paréntesis vacíos indican que no recibe datos declarados aquí; `End Sub` cierra el bloque. La sangría permite ver qué instrucciones pertenecen al procedimiento.
- `MsgBox "Libro de práctica listo"` muestra un cuadro de mensaje; `MsgBox` es una función incorporada que también puede devolver información sobre el botón pulsado. Aquí no necesitamos ese valor: la llamamos como instrucción y entregamos el mensaje sin paréntesis. Las comillas rectas delimitan el texto; no aparecen en el cuadro.
- Un **módulo estándar** es el lugar donde guardaremos el procedimiento. No lo escribas en una celda, ni como fórmula.

### ¿Por qué?

Una macro puede ahorrar trabajo, pero también cambiar archivos o datos. Una que solo muestra un mensaje ayuda a entender cómo se ejecuta sin poner documentos en riesgo.

### ¿Para qué?

Para distinguir el libro, el editor en el que escribes el código y el mensaje que confirma que el procedimiento se ejecutó.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Libro propio .xlsm → Editor VBA → Macro → Mensaje](../assets/mapa-01.svg)

</details>

### ¿Cómo?

**1. Comprueba el entorno.** Abre Excel de escritorio y crea un libro en blanco. Si solo tienes Excel web, no puedes realizar esta práctica allí. Consulta [las limitaciones de VBA en Excel web](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web). PUCMM anuncia [Microsoft 365 para estudiantes](https://www.bienestar-estudiantil.wh200.pucmm.edu.do/servicios/beneficios-estudiantiles/); comprueba tu acceso de escritorio antes de continuar. No presupongas que tienes licencia ni compres una para el ejercicio.

**2. Guarda el libro.** Crea una carpeta personal de prácticas sin información real. En Excel usa Archivo → Guardar como, escribe LaboratorioVBA y elige el tipo Libro de Excel habilitado para macros (*.xlsm). No abras un libro descargado con macros ni modifiques el Centro de confianza. Si tu organización bloquea las macros, respeta la política y deja el ejercicio pendiente.

**3. Abre el editor.** En Windows, habilita la pestaña Programador/Desarrollador desde Archivo → Opciones → Personalizar cinta de opciones. En macOS localiza Programador en las preferencias de la cinta. En esa pestaña, abre Visual Basic. Dentro del editor selecciona tu propio libro `LaboratorioVBA.xlsm` en el explorador de proyectos; usa Insertar → Módulo. No agregues procedimientos a un libro ajeno.

**4. Escribe el procedimiento.** Predice qué aparecerá y qué ocurrirá con las celdas. Dentro del módulo escribe:

~~~vb
Sub Saludo()
    MsgBox "Libro de práctica listo"
End Sub
~~~

En el editor, coloca el cursor dentro de Saludo y usa Ejecutar → Ejecutar Sub/UserForm (F5 en Windows). Solo debería aparecer un cuadro con `Libro de práctica listo`. Acepta el mensaje. Verifica que ninguna celda cambió. Guarda tu libro en formato .xlsm. También puedes regresar a Excel, abrir Macros en Programador y seleccionar Saludo.

**Si algo no coincide:** si la macro no aparece, comprueba que esté en un módulo estándar y que estás mirando el libro correcto. Si falta la comilla final, el editor señalará un error de sintaxis. Corrígelo y ejecuta de nuevo. Si una política bloquea la ejecución, no actives todas las macros ni deshabilites las protecciones; consulta al responsable del equipo.

### ¿Cuándo usarlo?

Cuando quieras ensayar una automatización en un libro propio antes de permitir que trabaje con datos. Más adelante aprenderás a identificar explícitamente hojas, rangos y libros.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En libro propio ficticio, muestra «Biblioteca lista». | El procedimiento propio muestra el mensaje y no cambia ninguna celda. |
| Intermedio | Crea dos procedimientos con mensajes distintos; ejecuta uno y luego otro sin modificar celdas. | Cada llamada muestra su mensaje correspondiente sin modificar hojas. |
| Difícil | Cierra y reabre copia .xlsm de tres mensajes, registra origen y qué aparece en cada procedimiento, confirma celdas intactas. | El módulo permanece tras reabrir la copia y se comprueban los tres mensajes con celdas intactas. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tus resultados](../practicas/01-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Sub abre procedimiento y End Sub lo cierra. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Práctica

Cambia el mensaje de Saludo a `Inicia la revisión de tareas`. Antes de ejecutar, predice si cambia alguna celda. Guarda y verifica. Si puedes, cierra y vuelve a abrir tu propio libro y comprueba que el módulo sigue presente (solo si la política de macros lo permite).

- [Pistas](../practicas/01-pistas.md)
- [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Excel VBA](https://learn.microsoft.com/en-us/office/vba/api/overview/excel) · [MsgBox](https://learn.microsoft.com/en-us/office/vba/language/reference/user-interface-help/msgbox-function) · [Excel web y macros](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web) · [Mostrar pestaña Programador](https://support.microsoft.com/en-us/office/show-the-developer-tab-e1192344-5e56-4d45-931b-e5fd9bea2d45). Se consultó el [índice de GoalKicker](https://goalkicker.com/ExcelVBABook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Portada](../README.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En libro ficticio, predice qué muestra una macro llamada Inicio que contiene MsgBox "Aula lista"; cambia solo el mensaje a "Fin".
- **7 días:** resuelve la recuperación de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1), indicando qué parte aplica a Macro, libro y módulo.
- **30 días:** completa la transferencia de [módulo 1](../evaluaciones/EVALUACIONES.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 02](02-variables-y-funciones-sencillas.md) cuando hayas terminado las prácticas.
