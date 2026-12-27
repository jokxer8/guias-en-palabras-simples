# 08 · Trae cambios remotos sin integrarlos a ciegas

[Anterior](07-conecta-tu-repositorio-con-un-remoto-privado.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](09-resuelve-un-conflicto-de-texto.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras origen, rama local y remoto.

`fetch` actualiza referencia remota; `origin/main` es referencia local de lo visto en remoto; `rev-list --left-right --count A...B` cuenta registros exclusivos de cada lado.

`HEAD..origin/main` enumera lo que está en la referencia remota pero no en HEAD; `HEAD...origin/main` con `--left-right --count` cuenta exclusivos de cada lado; `&&` solo continúa si el comando anterior tuvo éxito. `cat` muestra el archivo.

**Predice antes de comprobar:** Predice archivos e historial inmediatamente después de fetch y tras integración rápida.

Editaste tu lista de práctica desde la web. Antes de incorporar ese cambio, quieres ver qué se modificó y si tu historial local puede avanzar sin conflictos.

`origin/main` en tu equipo no es tu rama `main`: es el último estado de la rama remota que Git conoce. `git fetch` refresca esa información sin editar tu lista. Después `git diff` compara el contenido, y `git rev-list --left-right --count` cuenta los registros exclusivos de cada lado.

## ¿Por qué?
Recibir un cambio y aplicarlo son decisiones distintas. Puedes inspeccionar primero y continuar solo si comprendes lo que llegará.

## ¿Para qué?
`fetch` actualiza la referencia que Git conserva del remoto, como `origin/main`, sin cambiar tus archivos de trabajo. Un **avance rápido** ocurre cuando tu rama solo necesita avanzar por el historial existente.

## ¿Cómo?

```text
Antes:   main local → A       origin/main → A
fetch:   main local → A       origin/main → A → B
Avance:  main local → A → B   origin/main → A → B
```

1. Usa únicamente la lista ficticia del capítulo 07. En GitHub, agrega `Fruta` al final de `lista.txt` en `main` y registra ese cambio. Si las reglas no permiten escribir en `main`, no las cambies para practicar.
2. En la copia local, verifica que estás en `main` y que no hay cambios sin guardar. Si hay algo distinto, detente antes de continuar.

```bash
git status -sb
git fetch origin &&
git log --oneline HEAD..origin/main &&
git diff HEAD origin/main -- lista.txt &&
git rev-list --left-right --count HEAD...origin/main
```

3. Si ves `0  1` (cero registros solo locales y uno solo remoto) y la diferencia agrega únicamente `Fruta`, aplica el avance rápido. Si ambos números son mayores que cero, las ramas **divergieron**: cada una tiene trabajo que la otra no contiene. No fuerces el cambio; el conflicto se enseña en el 09.

```bash
git merge --ff-only origin/main &&
git rev-list --left-right --count HEAD...origin/main &&
cat lista.txt
```

## ¿Cuándo usarlo?
Antes de incorporar cambios de otra máquina o de la web, sobre todo si no sabes qué se modificó desde tu última sesión.

**Ponlo a prueba:** Dibuja qué pasa con `main`, `origin/main` y el texto de `lista.txt` justo después de `fetch`, antes de integrar. Si el conteo fuese `1  1`, explica qué te impediría aplicar los pasos de avance de este ejercicio.

## Comprueba el resultado
Tras descargar y antes de integrar, `cat lista.txt` aún no muestra `Fruta`. Tras integrar, sí la muestra y los dos contadores quedan en cero.

## Un paso más
La protección `--ff-only` rechaza una integración que requeriría combinar historias. No sustituye la inspección del texto ni protege cambios que ya aceptaste.

**Fuentes:** [Git: descargar](https://git-scm.com/docs/git-fetch) y [Git: combinar](https://git-scm.com/docs/git-merge).

**Verificación editorial:** Ejercicio de Git reproducido con un remoto local. La creación y autenticación del repositorio privado de GitHub no se probaron.

### Mapa de la idea · Separar descarga e integración

Lee el recorrido sin asumir un resultado: Historial local → Fetch → Comparación → Decide si integrar.

~~~mermaid
flowchart LR
 A["Historial local"] --> B["Fetch"] --> C["Comparación"] --> D["Decide si integrar"]
~~~

## Tres retos independientes

Para el fácil, revisión A local, revisión B remota incorpora línea «Sala»; A es ancestro de B. Para 0 y 2 y 1 y 1, el primer valor cuenta commits exclusivos locales y el segundo los exclusivos de la referencia remota.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Descarga una actualización de remoto de ensayo y observa archivo antes de integrar. **Aceptación:** Presenta las referencias antes y después de descargar y el contenido local antes de integrar.

### Intermedia · transfiere

Con conteo 0 y 2, integra leyendo diff antes. **Aceptación:** Lee las diferencias de los dos registros recibidos y contrasta referencias y contenido una vez integrada la actualización.

### Difícil · decide

Con conteo 1 y 1, determina por qué no basta fetch o ff-only. **Aceptación:** Explica qué representa cada lado del conteo y qué decisión preserva el historial que existe en ambos lados.

**Diagnóstico:** Si ambas ramas tienen registros exclusivos, no insistas con avance directo.

[Pistas graduales](../practicas/08-pistas-3-0.md) · [Rectifica tu solución](../practicas/08-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Maqueta: local A, remoto B hijo de A; fetch y describe qué referencia cambia y qué archivo no.
- 7 días: Con base dos commits detrás, consulta cambios antes de avance y confirma ambos.
- 30 días: Local B y remoto C son hijos distintos de A; clasifica el conteo y explica por qué avance directo no basta.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 09](09-resuelve-un-conflicto-de-texto.md).
