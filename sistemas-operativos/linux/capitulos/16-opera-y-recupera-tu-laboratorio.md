# 16 · Proyecto integrador: opera y recupera tu laboratorio

[Anterior](15-programa-y-verifica-un-respaldo-pequeno.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](17-aisla-la-causa-de-un-servicio-local.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **estado del servicio y respaldo probado** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

Simular ausencia consiste en apartar una copia de trabajo, no eliminar el original; la copia de referencia da una segunda comparación.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Punto acumulativo 11–15; ningún fichero original debe alterarse.

## Antes de seguir

El respaldo del capítulo 15 conserva un archivo ficticio. Aquí `mv` aparta una copia de trabajo dentro de un escenario nuevo, `test` comprueba que dejó de estar en ese lugar y `cmp` compara lo restaurado con la referencia apartada. Antes de probar, explica qué evidencia faltaría si solo compararas dos archivos y no hubieras comprobado que el destino estaba vacío.

Un compañero te pregunta: «Si perdemos la lista de trabajo, ¿podemos recuperar su contenido?». En este proyecto no mejoras la infraestructura: demuestras qué se recupera y qué todavía no se ha probado.

## ¿Por qué?
Un servicio sin errores no demuestra que el archivo recuperado sea correcto. El estado del servicio, la existencia de una copia y la identidad del contenido son pruebas distintas.

## ¿Para qué?
Una **evidencia** es un resultado que otra persona puede comprobar: una hora observada, una comparación exitosa o el alcance exacto del ensayo.

## ¿Cómo?

```text
1. Observa el servicio y su registro
2. Confirma la copia disponible
3. Simula ausencia en una carpeta nueva
4. Recupera → compara → registra el alcance
```

1. Usa únicamente la VM y el respaldo ficticio del capítulo 15. En la misma terminal, consulta `journalctl --user-unit="$unidad.service" -n 12 --no-pager`. Si cerraste la terminal o no sabes cuál fue la carpeta, repite el 15 en un directorio nuevo. No selecciones una ruta real. Confirma que el original y la copia aún coinciden.
2. Crea un escenario nuevo, aparta la versión de trabajo dentro de ese escenario y comprueba que quedó ausente. Aquí no borras archivos.

```bash
cmp -- "$laboratorio/original.txt" "$laboratorio/copia/original.txt" &&
ensayo=$(mktemp -d "$laboratorio/ensayo-XXXXXXXX") &&
mkdir -- "$ensayo/trabajo" "$ensayo/apartado" &&
cp -- "$laboratorio/original.txt" "$ensayo/trabajo/lista.txt" &&
mv -- "$ensayo/trabajo/lista.txt" "$ensayo/apartado/lista.txt" &&
test ! -e "$ensayo/trabajo/lista.txt" &&
printf '%s\n' 'Ausencia simulada.'
```

3. Solo si viste «Ausencia simulada», restaura desde el respaldo. La versión apartada sirve como referencia independiente de la copia restaurada.

```bash
cp -- "$laboratorio/copia/original.txt" "$ensayo/trabajo/lista.txt" &&
cmp -- "$ensayo/apartado/lista.txt" "$ensayo/trabajo/lista.txt" &&
printf '%s\n' 'Contenido recuperado e idéntico.'
```

4. Deja una ficha corta. Completa solo datos observados, no los de la maqueta.

| Qué compruebo | Evidencia que anoto |
| --- | --- |
| Ejecución de la tarea | Hora del diario, o «no disponible» |
| Ausencia simulada | Ruta de práctica y mensaje observado |
| Recuperación | Resultado de `cmp` |
| Alcance | Un archivo ficticio, una VM, mismo disco |

## ¿Cuándo usarlo?
Antes de afirmar que un procedimiento de respaldo es recuperable. El mismo orden sirve para ensayos más grandes, pero sus resultados no se pueden extrapolar.

## Comprueba el resultado
El destino no existía antes de recuperar. Después existe y coincide con la referencia. Puedes presentar las tres evidencias o identificar cuál no conseguiste.

## Un paso más
Si la copia no existe o no coincide, detente. Conserva el origen y la evidencia; un intento de «arreglo» no debe destruir lo que permitirá entender el fallo. En el 17 distinguirás causas antes de modificar un servicio.

**Fuentes:** [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) y [GNU Diffutils: comparación con cmp](https://www.gnu.org/software/diffutils/manual/html_node/Invoking-cmp.html).

**Verificación editorial:** Probado el 7 de diciembre de 2026 en una VM desechable de Ubuntu 24.04 LTS con systemd 255. Después de verificar el respaldo programado, se simuló la ausencia del archivo de trabajo, se restauró desde la copia y se comprobó con `cmp` que el contenido era idéntico a la referencia. Se usó un archivo ficticio en el mismo disco; no se probó recuperación ante pérdida del disco.

### Mapa de la idea · Diagnóstico de laboratorio

Lee el recorrido sin asumir un resultado: Síntoma → Hipótesis → Comprobación segura → Verificación y registro.

~~~mermaid
flowchart LR
 A["Síntoma"] --> B["Hipótesis"] --> C["Comprobación segura"] --> D["Verificación y registro"]
~~~

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta de aula: unidad activa; copia contiene ficha azul; restaurado en carpeta vacía dice azul. Variantes: archivo esperado ausente antes, recuperado azul después; otro recuperado rojo.

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | Lista qué evidencia corresponde a servicio, copia y recuperación. | Tres evidencias etiquetadas por función, con referencia o límite de prueba. |
| Intermedia · transfiere | En un escenario ficticio, documenta la ausencia y restauración separando ambas observaciones. | Registro de estado antes/después en escenario descartable; deja clara la ausencia simulada y el origen preservado. |
| Difícil · decide | Prepara bitácora de un fallo de restauración con hipótesis y nueva comprobación, sin destruir datos. | Bitácora del fallo de recuperación con observación, hipótesis, criterio de comparación y acción no destructiva. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-16) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-16).

**Recuperación activa:**

- **24 horas:** Servicio activo y archivo recuperado de nombre correcto pero texto distinto: prepara una ficha de resultado parcial y comprobaciones pendientes.
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 06](../EVALUACIONES-ACUMULATIVAS.md#recuperación-06); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-06); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 06. Intenta [la evaluación acumulativa del módulo 06](../EVALUACIONES-ACUMULATIVAS.md#módulo-06) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-06) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](17-aisla-la-causa-de-un-servicio-local.md).
