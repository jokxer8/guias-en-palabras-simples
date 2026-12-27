# 09 · Resuelve un conflicto de texto en dos ramas locales

[Anterior](08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](10-entrega-y-recupera-una-version.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras dos ramas y diferencias.

Marcadores `<<<<<<<`, `=======`, `>>>>>>>` separan propuestas; no forman parte del archivo final; `git add` señala resolución preparada.

`mktemp -d`, `$()` y `&&` preparan una carpeta de práctica sin continuar tras un fallo; `printf` con `>` reemplaza únicamente el texto ficticio. `commit -am` prepara cambios de archivos previamente registrados. `--cached` es equivalente a `--staged` en diff; `--check` detecta marcadores de conflicto y ciertos errores de espacios, no verifica el acuerdo humano. `commit.gpgsign false` aquí se limita al repositorio desechable; no modifiques tu configuración general.

**Predice antes de comprobar:** Predice qué datos conservar cuando el acuerdo combina ambas versiones.

Tú cambiaste la hora de una reunión y otra persona añadió el lugar en la misma línea. El resultado correcto necesita los dos datos.

Una fusión combina los aportes de dos ramas. Si ambas reescribieron la misma línea, Git puede detenerse y marcar las dos versiones. Vas a leer las marcas, elegir el contenido y usar `git add` para indicar que esa decisión quedó preparada, como en el capítulo 01.

## ¿Por qué?
Si ambas ramas cambian la misma parte de un archivo, Git no siempre puede elegir qué texto conservar. Detiene la fusión para que lo decidas tú.

## ¿Para qué?
Un **conflicto** es una decisión pendiente, no un archivo perdido. Puedes leer las dos versiones, escribir una solución propia y conservar ambos historiales.

## ¿Cómo?

![BASE: 10:00; RAMA PRINCIPAL: 11:00; OTRA RAMA: Sala B; ACUERDO: 11:00, sala B](../assets/09-esquema.svg)

```text
                  ┌─ main:  Reunión: 11:00 ───┐
Base: 10:00 ──────┤                            ├─ Reunión: 11:00, sala B
                  └─ lugar: Reunión: 10:00, sala B ─┘
```

Abre una terminal Bash. En este laboratorio, el escenario se crea desde cero; no se usa ningún remoto. El bloque fija la identidad únicamente en el repositorio de práctica.

```bash
laboratorio=$(mktemp -d) &&
cd "$laboratorio" &&
git init -b main &&
git config --local user.name "Guía Git" &&
git config --local user.email "guia@example.invalid" &&
git config --local commit.gpgsign false &&
printf '%s\n' 'Reunión: 10:00' > agenda.txt &&
git add agenda.txt &&
git commit -m "Guarda la hora inicial" &&
git switch -c lugar &&
printf '%s\n' 'Reunión: 10:00, sala B' > agenda.txt &&
git commit -am "Añade la sala" &&
git switch main &&
printf '%s\n' 'Reunión: 11:00' > agenda.txt &&
git commit -am "Ajusta la hora"
```

En esa misma terminal ejecuta `git -c rerere.enabled=false merge lugar`. Debe detenerse con un conflicto. `git status --short` mostrará `UU agenda.txt`. Abre el archivo o léelo con `cat`: entre `<<<<<<<` y `=======` verás tu lado; entre `=======` y `>>>>>>>`, el que llega. Puede aparecer un bloque adicional con la base según tu configuración.

En este ejercicio de una sola línea sustituye todo el archivo por el acuerdo. En uno real editarías solo las secciones en conflicto, conservando el resto.

```bash
printf '%s\n' 'Reunión: 11:00, sala B' > agenda.txt &&
git add agenda.txt &&
git diff --cached --check &&
git commit -m "Combina la hora acordada con la sala"
```

## ¿Cuándo usarlo?
Al combinar cambios que compiten por el mismo texto, después de confirmar qué debe quedar. Si no tienes ese acuerdo y empezaste con la rama limpia, `git merge --abort` cancela esta fusión antes del commit.

**Ponlo a prueba:** Antes de editar el conflicto, escribe qué dato aceptas de cada lado y qué línea debería quedar. Si otro caso cambiara la hora a dos horas incompatibles, explica por qué necesitarías un acuerdo antes de registrar la solución.

## Comprueba el resultado
`cat agenda.txt` debe mostrar `Reunión: 11:00, sala B`. `git log -1 --format=%P` muestra dos identificadores de commits padres. `git status --short` no debería mostrar nada.

## Un paso más
Que Git acepte el archivo no significa que la decisión sea correcta. Comprueba el resultado con un criterio concreto: aquí la hora es 11:00 **y** la sala es B. En código, esa comprobación suele ser una prueba.

**Fuente:** [Manual oficial de git merge](https://git-scm.com/docs/git-merge).

## Tres retos independientes

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Choque de sala B frente a C con acuerdo C; escribe archivo final. **Aceptación:** Muestra una propuesta de contenido que cumple el acuerdo de sala y comprueba que no quedaron marcadores.

### Intermedia · transfiere

Dos ramas cambian «10:00, A» a «11:00, A» y «10:00, B»; acuerdo ambas. **Aceptación:** Redacta el archivo final, coteja cada condición acordada por separado y conserva evidencia de ambos aportes.

### Difícil · decide

Dos ramas cambian la hora a 11 y 12, sin acuerdo. Decide qué hacer. **Aceptación:** Distingue los dos cambios incompatibles y formula qué acuerdo necesitas antes de producir el registro final.

**Diagnóstico:** Si todavía aparecen marcadores, no registres; revisa diff y criterio de contenido.

[Pistas graduales](../practicas/09-pistas-3-0.md) · [Rectifica tu solución](../practicas/09-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Sala A frente a D; acuerdo D. Dibuja el fichero limpio.
- 7 días: Ramas cambian «08:00, Norte» a «09:00, Norte» y «08:00, Sur»; acuerdo ambos cambios. Escribe salida.
- 30 días: Dos ramas cambian hora a 10 y 13 sin acuerdo; propone qué evidencia solicitar y no completes integración.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 10](10-entrega-y-recupera-una-version.md).
