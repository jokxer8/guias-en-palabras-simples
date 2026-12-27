# Pistas · Capítulo 13

[← Volver al capítulo](../capitulos/13-crea-un-entorno-de-practica-aislado.md) · [Rectifica tu solución](13-rectifica-tu-solucion.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Un entorno nuevo contiene pyvenv.cfg, archivo que describe la configuración del intérprete.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Al crear .venv, dónde guardarías el archivo de texto de biblioteca para que siga disponible si reconstruyes el entorno?

</details>

<details><summary>Pista 3 · Organiza</summary>

Organiza la carpeta biblioteca, .venv dentro y el código junto a .venv, no dentro.

</details>

<details><summary>Pista 4 · Estructura</summary>

Completa la ruta `.venv/____` con el nombre del archivo de configuración que ya viste; comprueba que existe y decide qué demuestra esa observación sobre el entorno.

</details>


## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

El entorno se crea desde una carpeta vacía con el módulo venv y la opción que evita instalar pip.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Guarda el programa fuera del entorno. Usa sys para mostrar si sus dos prefijos son diferentes.

</details>

<details><summary>Pista 3 · Organiza</summary>

Multiplica las horas por 60 y predice qué salida no depende del intérprete.

</details>

<details><summary>Pista 4 · Estructura</summary>

Ejecuta el archivo con la ruta del entorno y con la instalación base. Anota qué cambia.

</details>


## Difícil

<details><summary>Pista 1 · Recuerda</summary>

El aislamiento lo prueba la diferencia entre sys.prefix y sys.base_prefix; pyvenv.cfg solo prueba creación.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Si la ficha dice False, se cambió el código o solo la ruta del intérprete? Compara ambos prefijos para esa ejecución.

</details>

<details><summary>Pista 3 · Organiza</summary>

Conserva el archivo y la fórmula; ejecuta con intérprete base y con el de .venv; deja una tabla de ruta, prefijos y salida.

</details>

<details><summary>Pista 4 · Estructura</summary>

Ejecuta el archivo por .venv/bin/python (Linux/macOS) o .venv\Scripts\python.exe (Windows) y luego por el intérprete base; cambia solo la ruta.

</details>
