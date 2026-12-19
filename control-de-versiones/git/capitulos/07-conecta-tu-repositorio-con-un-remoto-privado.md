# 07 · Conecta tu repositorio local con un remoto privado

[Anterior](06-revierte-un-cambio-ya-registrado.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md)

Tienes una lista con su historial en tu equipo. Quieres guardar una versión en un espacio privado y saber exactamente cuál llegó.

Un remoto es otro repositorio. `git remote add` asocia la dirección con el nombre `origin`; no envía tu trabajo. `git ls-remote` consulta qué referencias tiene ese destino y `git push` es el paso que envía la rama. El identificador del commit sirve para comparar ambos extremos.

## ¿Por qué?
Guardar cambios con Git no los envía a otra parte. Un commit local sigue en tu equipo hasta que lo compartes.

## ¿Para qué?
Un **remoto** es otro repositorio al que puedes enviar registros. `origin` es el nombre corto que le daremos. Un **commit** es una versión registrada con un identificador propio.

## ¿Cómo?

```text
Tu equipo: main (registro A) ── push ──► repositorio privado: main (registro A)
```

1. En GitHub, crea un repositorio **privado**, vacío y solo de práctica. No lo inicialices con README, licencia ni archivo de exclusiones. Copia su URL HTTPS, sin contraseñas ni tokens.
2. En Git Bash o una terminal con Git y Bash, crea un laboratorio nuevo. La identidad ficticia se guarda solo en el repositorio de práctica; GitHub no verificará que eres dueño de ese correo.

```bash
laboratorio=$(mktemp -d) &&
git init -b main "$laboratorio/lista" &&
cd "$laboratorio/lista" &&
git config --local user.name "Persona de práctica" &&
git config --local user.email "practica@example.invalid" &&
printf '%s\n' 'Pan' 'Leche' > lista.txt &&
git add lista.txt &&
git commit -m "Guarda una lista de práctica"
```

3. Sustituye el valor de `url` y confirma que la URL mostrada es la de tu repositorio privado. Si GitHub pide autenticación, usa el acceso configurado por tu cliente, nunca escribas credenciales dentro de la URL. Si la comprobación de referencias devuelve un error o muestra ramas, detente: el destino no se ha confirmado vacío.

```bash
url='https://github.com/TU-USUARIO/TU-REPO-PRIVADO.git'
git remote add origin "$url"
git remote -v
git ls-remote --heads origin
```

4. Solo si el destino es correcto y la consulta terminó sin referencias y sin error, envía `main`. `-u` recuerda qué rama remota corresponde a tu rama local.

```bash
git push -u origin main &&
git rev-parse HEAD &&
git ls-remote origin refs/heads/main &&
git status -sb
```

## ¿Cuándo usarlo?
La primera vez que enlazas un historial local con un destino nuevo. Si el destino ya tiene historial, clónalo o revisa cómo se relacionan los historiales antes de enviar; no fuerces la subida.

**Ponlo a prueba:** Antes del envío, explica por qué una rama que ya aparece en la consulta es motivo para detenerte. Después, señala los dos valores que compararías para demostrar que llegó el registro correcto.

## Comprueba el resultado
La huella local coincide con la primera columna de la consulta remota y `git status -sb` muestra `main...origin/main`. En GitHub, comprueba que el repositorio sigue marcado como privado y contiene únicamente la lista ficticia.

## Un paso más
Privado no equivale a respaldo probado ni autoriza subir secretos. Si te equivocaste de URL y todavía no enviaste nada, usa `git remote set-url origin URL_CORRECTA` y comprueba nuevamente.

**Fuentes:** [Git: remotos](https://git-scm.com/docs/git-remote) y [Git: enviar cambios](https://git-scm.com/docs/git-push).

**Verificación editorial:** Ejercicio de Git reproducido con un remoto local. La creación y autenticación del repositorio privado de GitHub no se probaron.
