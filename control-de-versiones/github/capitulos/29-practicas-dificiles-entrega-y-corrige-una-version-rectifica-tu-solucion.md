# 29 · Rectifica tu solución

[Volver al ejercicio](29-practicas-dificiles-entrega-y-corrige-una-version.md) · [Pistas](29-practicas-dificiles-entrega-y-corrige-una-version-pistas.md)

En la rama de práctica, crea `guias/inicio.md` con el texto «Inicio del taller» y agrega `.github/workflows/revisa-guia.yml`:

```yaml
name: Revisa la guía
on: pull_request
permissions:
  contents: read
jobs:
  comprobar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: Comprueba la página de inicio
        run: test -s guia/inicio.md
```

Abre la propuesta únicamente en tu repositorio privado. En el registro conserva el enlace al paso fallido. Corrige la última línea a `run: test -s guias/inicio.md` y confirma que la nueva ejecución corresponde al cambio corregido. `test -s` exige que el archivo exista y no esté vacío; no comprueba si su texto es correcto.

Si vas a practicar la pantalla de entregas, fusiona solo en tu repositorio desechable después del chequeo. Revisa también el archivo y la condición en la revisión fusionada. Si el identificador de la ejecución verde no coincide con el de la revisión fusionada, anota los dos y no atribuyas al segundo una ejecución que no tuvo. Prepara el borrador indicando la etiqueta y la revisión de destino previstas; no publiques.

**Ejemplo de notas:** «Se corrigió la ruta que revisa la página de inicio. Evidencia: [enlace al fallo] y [enlace a la ejecución correcta]; revisión verificada: [identificador]. La prueba confirma existencia y contenido no vacío, no comprueba enlaces ni redacción».
