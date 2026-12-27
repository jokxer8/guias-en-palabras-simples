# 24 · Comprueba documentación al abrir una propuesta

[Anterior](23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](25-escribe-notas-de-version-verificables.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras workflow y código de salida.

YAML usa sangría; `test -s` comprueba existencia con contenido; `$?` lee salida anterior; `permissions` limita acceso.

`uses: actions/checkout@v7` indica acción y versión, `with` configura opciones, `persist-credentials: false` evita conservar credenciales, `shell: bash` indica intérprete, `run: |` conserva varias líneas. `if test -s ...; then` pregunta si existe con tamaño positivo; `else` se toma si falla y `fi` cierra; `printf` escribe texto, `>&2` lo envía a errores, `exit 1` señala fallo. En la alternativa local `;` separa órdenes y `$?` muestra el código de la anterior.

**Predice antes de comprobar:** Predice archivo ausente, vacío y con contenido; contrasta paso, no color global.

En el capítulo anterior comprobaste una corrección a mano. Ahora quieres que GitHub avise si desaparece un archivo que el README promete.

Antes de usar el flujo, distingue dos partes: el evento `pull_request` decide cuándo se intenta ejecutar y el paso de comprobación decide si `ejemplos/datos.txt` existe con contenido. Archivo ausente y archivo vacío son casos distintos con el mismo resultado esperado para esta regla.

## ¿Por qué?
Un enlace puede quedar roto al renombrar una carpeta aunque el texto del README no haya cambiado.

## ¿Para qué?
Un **flujo de trabajo** de GitHub Actions es un conjunto de pasos que se ejecuta al ocurrir un evento. Aquí solo revisa si un archivo concreto existe y no está vacío.

## ¿Cómo?

```text
Propuesta nueva o actualizada
         ↓
¿ejemplos/datos.txt existe y tiene contenido?
       sí ↓                   ↓ no
    Prueba pasa           Prueba falla
```

En un repositorio privado y desechable, confirma que Actions está habilitado y que el consumo cabe en la cuota incluida. Si no puedes comprobarlo, usa la alternativa local. No incluyas secretos. Conserva los archivos del ejercicio anterior aparte.

1. En la rama predeterminada del repositorio de práctica deja `ejemplos/datos.txt` con datos ficticios y guarda este flujo como `.github/workflows/comprueba-documentacion.yml`.
2. No uses un disparador con acceso elevado ni añadas permisos de escritura. `contents: read` permite leer el contenido; no concede permiso para modificarlo. El ejemplo usa el ejecutor alojado de GitHub y la acción oficial de descarga del repositorio.

```yaml
name: Comprueba documentación
on:
  pull_request:
permissions:
  contents: read
jobs:
  revisa-ejemplo:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          persist-credentials: false
      - name: Comprueba que el ejemplo tiene contenido
        shell: bash
        run: |
          if test -s ejemplos/datos.txt; then
            printf '%s\n' 'Ejemplo presente y no vacío.'
          else
            printf '%s\n' 'Falta ejemplos/datos.txt o está vacío.' >&2
            exit 1
          fi
```

3. Crea una rama de práctica, modifica solo el README y abre una propuesta. En **Comprobaciones** (*Checks*), identifica el paso y su resultado. En esa misma rama guarda una segunda versión donde el archivo ficticio queda vacío. Verifica que el paso falla con el mensaje previsto. Restituye el texto ficticio en otro commit y comprueba que vuelve a pasar. No fusiones si no te hace falta.

**Alternativa local:** desde la raíz de una copia desechable ejecuta `test -s ejemplos/datos.txt; printf 'Código: %s\n' "$?"` con contenido y otra vez sin contenido. No cuenta como ejecución de Actions, aunque comprueba la misma condición.

## ¿Cuándo usarlo?
Para una regla repetible, objetiva y barata. Si necesitas saber si el ejemplo explica bien un tema, sigue haciendo una revisión humana.

**Ponlo a prueba:** Predice tres casos: archivo con contenido, archivo vacío y archivo ausente. Contrasta los resultados con el paso concreto y no atribuyas a ese paso un fallo que ocurrió antes de que se ejecutara.

## Comprueba el resultado
En la propuesta, abre **Comprobaciones** y selecciona la ejecución de la versión que acabas de guardar. Dentro de ella, abre el paso **Comprueba que el ejemplo tiene contenido**. No te quedes solo con el color del indicador: un paso anterior puede haber fallado antes de que se evalúe el archivo.

| Lo que ves | Qué significa | Qué hacer |
|---|---|---|
| `Ejemplo presente y no vacío.` | La comprobación se ejecutó y pasó. | Guarda el enlace de esta ejecución. |
| `Falta ejemplos/datos.txt o está vacío.` | La comprobación se ejecutó y detectó el caso previsto. | Restaura el texto ficticio en la misma rama y comprueba la ejecución nueva. |
| El paso no aparece o no llegó a ejecutarse. | Todavía no sabes si el archivo pasaría la prueba. | Si falló un paso anterior, lee ese error. Si no se creó ninguna ejecución, revisa la ubicación del flujo y que Actions esté habilitado. |

Conserva los enlaces de los tres resultados: pasó → falló al vaciar el archivo → volvió a pasar. Si hiciste solo la alternativa local, anota los códigos `0 → 1 → 0` y marca la prueba como local.

## Un paso más
Este control no revisa enlaces externos ni la calidad del contenido. Antes de adoptar una acción en un proyecto real, revisa su origen y considera fijarla a un commit completo revisado.

**Fuentes:** [GitHub: sintaxis de flujos](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions) y [acción oficial checkout](https://github.com/actions/checkout).

**Verificación editorial:** El 7 de diciembre de 2026 se ejecutó el flujo del ejemplo en una propuesta de un repositorio privado de prueba: pasó con el archivo de ejemplo, falló en la comprobación prevista al dejarlo vacío (código 1) y volvió a pasar al restaurar el contenido. No se fusionó la propuesta ni se activó el flujo en este repositorio.

### Mapa de la idea · Comprobación automatizada

Lee el recorrido sin asumir un resultado: Propuesta abierta → Ejecución o bloqueo → Resultado identificado → Decisión con evidencia.

~~~mermaid
flowchart LR
 A["Propuesta abierta"] --> B["Ejecución o bloqueo"] --> C["Resultado identificado"] --> D["Decisión con evidencia"]
~~~

## Tres retos independientes

Ficha de prueba fácil: a.txt ausente, b.txt 0 bytes, c.txt 5 bytes. Intermedia: checkout Success, test -s devuelve 1, sin detalle de tamaño. Difícil: checkout Failure permiso denegado, test Skipped.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica tres casos de test -s en papel. **Aceptación:** Presenta una tabla de los tres escenarios, predicción del código y significado de cada resultado.

### Intermedia · transfiere

Interpreta log con checkout correcto y test 1. **Aceptación:** Identifica qué paso llegó a ejecutarse, cuál fue su código y qué regla evalúa, sin atribuir éxito a todo el flujo.

### Difícil · decide

Log falla antes de test por permisos. Explica estado y medida sin elevar permisos. **Aceptación:** Indica qué paso impidió ejecutar la prueba y una forma segura de comprobar localmente sin elevar permisos.

**Diagnóstico:** Si falla checkout, la prueba de archivo no se ejecutó; revisar causa.

[Pistas graduales](../practicas/24-pistas-3-0.md) · [Rectifica tu solución](../practicas/24-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Predice test -s con a.txt ausente, b.txt 0 bytes, c.txt 8 bytes.
- 7 días: Checkout OK, prueba test -s código 1 y ruta aparece con 0 bytes: explica qué falló.
- 30 días: Checkout denegado, test Skipped. Señala alternativa local autorizada sin elevar permisos.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 21–26](../EVALUACION-ACUMULATIVA.md#tramo-21-26). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 25](25-escribe-notas-de-version-verificables.md).
