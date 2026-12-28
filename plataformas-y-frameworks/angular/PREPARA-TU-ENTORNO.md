# Preparación inicial · Angular moderno

[← Portada](README.md) · [Primer capítulo](capitulos/01-que-es-angular-y-primera-app.md)

## Elige el recorrido

- **Conceptual:** lee los pares de archivos y predice qué vería una persona en la pantalla. Puedes elaborar todas las fichas de los dos primeros capítulos en papel; si no puedes ejecutar, registra «ejecución pendiente».
- **Laboratorio:** usa un proyecto vacío nuevo, con datos ficticios exclusivamente. El [Playground oficial](https://angular.dev/playground) ofrece una plantilla inicial sin instalar herramientas. Abre la plantilla Hello, World!, localiza el archivo TypeScript que arranca la aplicación y observa su componente inicial. Si la plantilla no muestra los mismos nombres de archivo, utiliza las equivalencias explicadas en el capítulo 01. No publiques ni compartas ese proyecto. No introduzcas archivos privados.
- **Local (opcional):** solo si dispones de Angular y sus dependencias compatibles. Un editor permite escribir archivos; la terminal recibe comandos de texto. No escribas comandos de terminal dentro del archivo TypeScript. Node.js ejecuta herramientas de desarrollo; npm administra paquetes (bibliotecas); Angular CLI crea y ejecuta proyectos. Cada comando siguiente se escribe por separado, dentro de una carpeta de práctica autorizada. `--version` solicita una versión; `-v` es una abreviatura. `ng version` informa de Angular y sus componentes. `cd` cambia la carpeta actual. `ng serve` inicia el servidor de desarrollo; abre en el navegador la dirección local que indique y detén el servidor con Ctrl+C cuando acabes.

```bash
node -v
npm -v
ng version
```

Si Angular CLI 22 ya está instalado, puedes crear una carpeta nueva con `ng new aula-angular` (crea el proyecto e instala sus dependencias; hazlo solo si decides autorizarlas en tu entorno de práctica). No necesitas servidor renderizado (SSR) para los ejemplos. Luego entra con `cd aula-angular` y ejecuta `ng serve` en ella. Si falta una herramienta, utiliza el recorrido conceptual o Playground; no descargues paquetes antiguos para forzar compatibilidad. Antes de sustituir código, conserva la versión inicial de los archivos de ese proyecto desechable. La consola del editor o de la terminal muestra los errores de compilación; el navegador también tiene una consola de diagnóstico (herramientas del desarrollador).

## Versiones verificadas el 28 de diciembre de 2026

Angular 22 está en soporte activo; Angular 21 en mantenimiento prolongado (LTS). Angular 2–20 están fuera de soporte; AngularJS 1.x terminó soporte oficial en enero de 2022 y no equivale a Angular moderno. Un proyecto Angular 22 requiere combinaciones compatibles:

| Pieza | Intervalos según la documentación oficial |
|---|---|
| Node.js | 22 desde 22.22.3; 24 desde 24.15.0; o 26 desde 26.0.0 (en cada caso, dentro de la misma versión mayor) |
| TypeScript | desde 6.0.0, menor de 6.1.0 |
| RxJS | 6 desde 6.5.3 o 7 desde 7.4.0 (dentro de la versión mayor) |

Que una versión sea más nueva no garantiza compatibilidad: por ejemplo, Node 25 no pertenece a los tres intervalos. Las herramientas del Playground pueden cambiar. Contrasta siempre [la matriz corriente](https://angular.dev/reference/versions), [soporte](https://angular.dev/reference/releases) y [preparación oficial](https://angular.dev/installation). No se solicita comprar, crear cuentas, ni instalar nada en el equipo del autor.
