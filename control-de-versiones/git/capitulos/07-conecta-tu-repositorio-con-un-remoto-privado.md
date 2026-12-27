# 07 · Conecta tu repositorio local con un remoto privado

[Anterior](06-revierte-un-cambio-ya-registrado.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras commits locales y ramas.

`remote add origin URL` registra dirección, no transfiere; `ls-remote --heads` consulta referencias; `push -u` envía rama y configura seguimiento. URL sin credenciales.

`laboratorio=$(mktemp -d)` guarda la ruta de una carpeta nueva; `&&` detiene la cadena al primer fallo; `$laboratorio` recupera su nombre, y las comillas protegen espacios. `printf '%s\n'` escribe una línea por argumento; `>` sustituye el archivo desechable. `rev-parse HEAD` muestra el hash completo; `status -sb` resume rama y estado. Sustituye TU-USUARIO y TU-REPO-PRIVADO únicamente con la dirección de tu repositorio ficticio.

**Predice antes de comprobar:** Predice qué ve el remoto antes y después del primer envío; contrasta hashes.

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

### Mapa de la idea · Conexión local y remoto

Lee el recorrido sin asumir un resultado: Repositorio local → Referencia remota → Repositorio autorizado → Comprueba destino y permisos.

~~~mermaid
flowchart LR
 A["Repositorio local"] --> B["Referencia remota"] --> C["Repositorio autorizado"] --> D["Comprueba destino y permisos"]
~~~

## Tres retos independientes

En papel, el remoto vacío es una copia privada autorizada de ensayo; en el difícil el remoto tiene el commit R y tu copia un L de origen independiente. Los identificadores son rótulos ficticios.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

En remoto privado de práctica, identifica dirección antes de enviar. **Aceptación:** Anota el nombre del remoto, su destino de práctica y el estado de sus referencias sin enviar nada.

### Intermedia · transfiere

Envía rama local a remoto vacío y compara hash. **Aceptación:** Contrasta el hash local con la referencia remota de la rama enviada, indicando si fue una ejecución o una maqueta.

### Difícil · decide

Remoto ya tiene una rama y commit distinto, decide sin modificarlo. **Aceptación:** Identifica la diferencia de referencias y justifica una decisión que conserve el trabajo remoto sin envío forzado.

**Diagnóstico:** Si aparece rama remota inesperada o error de autenticación, detente; no publiques claves ni fuerces.

[Pistas graduales](../practicas/07-pistas-3-0.md) · [Rectifica tu solución](../practicas/07-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Identifica en papel origen privado de práctica y rama local; explica qué representa cada uno.
- 7 días: Envía una revisión a remoto local vacío autorizado y compara identificadores de las dos copias.
- 30 días: Remoto ficticio ya tiene rama main con commit R y tu copia tiene L independiente; decide antes de enviar y no fuerces.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 08](08-trae-cambios-remotos-sin-integrarlos-a-ciegas.md).
