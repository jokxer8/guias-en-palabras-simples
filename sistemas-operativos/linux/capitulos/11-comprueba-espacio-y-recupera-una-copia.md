# 11 · Comprueba espacio y recupera una copia

[← Capítulo 10](10-instala-y-retira-un-paquete.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 12](12-entiende-la-red-de-tu-maquina-virtual.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **ruta y permisos** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`df -h` informa capacidad, `du -sh` ocupa de una carpeta; `tar` agrupa archivos, `cmp` compara bytes.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** Solo destinos vacíos y archivos de prueba; no sudo ni copias ajenas.

## Antes de seguir

En el ejemplo, `df` responde cuánto espacio queda en el sistema de archivos y `du` cuánto ocupa una carpeta. Después `tar` reúne y recupera el archivo de prueba en destinos distintos. La huella te permite comparar lo recuperado con el original y `cmp` coteja directamente el contenido. Antes de seguir, explica qué podrías concluir si `tar` lista el nombre correcto pero `cmp` detecta una diferencia.

Hiciste una copia. ¿Puedes recuperar el archivo sin tocar el original?

**Meta:** Distingue el espacio libre del tamaño de una carpeta y restaura sin reemplazar.  
**Antes de empezar:** Usa tu Ubuntu de práctica. No uses `sudo`, carpetas personales ni copias ajenas. Ejecuta los bloques por orden en la misma terminal.

## 1. Distingue libre y ocupado

- **¿Por qué?** El espacio libre pertenece al sistema de archivos, no a una carpeta.
- **¿Para qué?** Saber si hay espacio para una copia y qué tamaño tiene tu carpeta.
- **¿Cómo?** `df -h` muestra capacidad; `du -sh` estima el espacio que usa una carpeta.
- **¿Cuándo usarlo?** Antes de copiar o restaurar archivos.

## 2. Comprueba el contenido recuperado

- **¿Por qué?** Poder listar una copia no demuestra que puedas recuperar su contenido.
- **¿Para qué?** Restaurar un archivo aparte y comparar sus bytes.
- **¿Cómo?** Crea un archivo comprimido, mira qué contiene, restaura en una carpeta nueva y compara su huella SHA-256.
- **¿Cuándo usarlo?** Cuando quieras verificar un respaldo, antes de confiarle datos importantes.

```mermaid
flowchart LR
    A["Mide el espacio"] --> B["Restaura en otra carpeta"] --> C["Compara el original con lo recuperado"]
```

**El recorrido en texto:** Mide el espacio → Restaura en otra carpeta → Compara el original con lo recuperado.

## Práctica

Crea un directorio temporal nuevo y entra en él. El bloque usa una sesión hija: si no se crea o no puede entrar en el directorio, no ejecuta el resto.

```bash
(
  laboratorio=$(mktemp -d) && cd -- "$laboratorio" || exit 1
  pwd
  mkdir original restaurado || exit 1
  printf '%s\n' 'Documento de práctica' > original/nota.txt
  df -h .
  du -sh original
  sha256sum original/nota.txt
  tar -czf copia.tar.gz -C original nota.txt &&
    tar -tzf copia.tar.gz &&
    tar -xzf copia.tar.gz -C restaurado &&
    sha256sum original/nota.txt restaurado/nota.txt &&
    cmp original/nota.txt restaurado/nota.txt
)
```

El listado del archivo comprimido debe mostrar `nota.txt`; las dos huellas deben coincidir y `cmp` no debe mostrar diferencias. Guarda la ruta que imprimió `pwd` si quieres abrir ambos archivos después.

## Un paso más

Dos copias en el mismo disco sirven para estudiar una restauración, pero no cubren la pérdida de ese disco. Una huella coincidente solo verifica el archivo comparado.

**Fuente de consulta:** [Manual de GNU Tar](https://www.gnu.org/software/tar/manual/) · [Manual de GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html).

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta 10 GB libres y carpeta 2 GB. Dos notas aula.txt «azul», lista.txt «verde». Copia restaurada aula.txt dice «rojo».

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una ficha de 10 GB libres y carpeta 2 GB, distingue ambas medidas y qué dato se necesita para una copia. | Dos medidas etiquetadas en GB y su significado; identifica cuál consultarías antes de copiar. |
| Intermedia · transfiere | Usa datos ficticios de dos notas para planear copia y recuperación en directorio nuevo. | Esquema de origen, copia, restauración independiente y comprobación para dos archivos inventados. |
| Difícil · decide | Un archivo restaurado se llama igual pero difiere del original: diseña una ficha de comparación y decisión. | Ficha de comparación de nombres y contenido con decisión razonada; declara qué medio permanece intacto. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-11) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-11).

**Recuperación activa:**

- **24 horas:** Copia ficticia con dos nombres iguales al original pero una huella distinta: qué demuestra y qué sigue pendiente?
- **7 días (repaso individual):** Ficha: 800 MB libres; carpeta ocupa 120 MB. Copia listada contiene nota.txt y se recupera en otra carpeta, pero huella distinta. Separa dato de capacidad, tamaño y recuperación; decide si fue verificada.
- **30 días (repaso individual):** Alguien tiene respaldo de tres archivos de aula; aparecen los tres nombres, pero solo se comprobó coincidencia de bytes del primero. Propón procedimiento para verificar los otros dos sin tocar originales y explica por qué tres nombres correctos no bastan.

Trabaja con la ficha ficticia en papel. Después del intento, consulta la [rectificación individual](../REPASOS-INDIVIDUALES-RECTIFICACION.md#repaso-11).

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.


**Después de tus actividades:** Comprueba tu intento y registra ayuda o entorno pendiente antes de pasar. [Siguiente lectura →](12-entiende-la-red-de-tu-maquina-virtual.md).
