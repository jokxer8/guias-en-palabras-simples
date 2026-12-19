# 09 · Resuelve un conflicto de texto en dos ramas locales

[Anterior](08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](10-entrega-y-recupera-una-version.md)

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
