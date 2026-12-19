# 08 · Trae cambios remotos sin integrarlos a ciegas

[Anterior](07-conecta-tu-repositorio-con-un-remoto-privado.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](09-resuelve-un-conflicto-de-texto.md)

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
