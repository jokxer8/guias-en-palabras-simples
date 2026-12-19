# 24 · Comprueba documentación al abrir una propuesta

[Anterior](23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](25-escribe-notas-de-version-verificables.md)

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
