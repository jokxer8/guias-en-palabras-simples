# Rectifica los retos del capítulo 03

[Volver al capítulo](../capitulos/03-ignora-archivos-generados.md)

Consulta después de intentar y compara tu evidencia; no equivale a resolver sin ayuda.

## Fácil · reconoce

**Resultado:** a.txt permanece en disco y fuera de estado normal; nota visible..

**Razón y comprobación:** `.gitignore` es texto; `/` inicial limita a raíz y final indica carpeta; `git status --ignored` permite observar exclusiones; no desregistra archivos ya seguidos. Si tu resultado difiere, localiza la primera decisión distinta. Si el archivo sigue apareciendo como modificado, comprueba si ya estaba registrado.

## Intermedia · transfiere

**Resultado:** solo el de salida se ignora..

**Razón y comprobación:** `.gitignore` es texto; `/` inicial limita a raíz y final indica carpeta; `git status --ignored` permite observar exclusiones; no desregistra archivos ya seguidos. Si tu resultado difiere, localiza la primera decisión distinta. Si el archivo sigue apareciendo como modificado, comprueba si ya estaba registrado.

## Difícil · decide

**Resultado:** ignorar no deja de seguir un archivo; no borres ni cambies historial..

**Razón y comprobación:** `.gitignore` es texto; `/` inicial limita a raíz y final indica carpeta; `git status --ignored` permite observar exclusiones; no desregistra archivos ya seguidos. Si tu resultado difiere, localiza la primera decisión distinta. Si el archivo sigue apareciendo como modificado, comprueba si ya estaba registrado.
