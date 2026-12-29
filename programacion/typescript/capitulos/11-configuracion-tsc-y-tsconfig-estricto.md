# 11 · Configuración tsc y tsconfig estricto

[← Capítulo 10](10-modulos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12 · Dependencias y tipos declarados](12-dependencias-y-tipos-declarados.md)

**Meta:** Configurar una comprobación estricta reproducible, distinguir diagnóstico estático de salida y evitar ejecutar JavaScript viejo.

### Antes de continuar

Retoma [tipos básicos](02-variables-y-tipos-basicos.md), [null y guardas](04-condiciones-uniones-null-y-estrechamiento.md) y [módulos](10-modulos.md). Requiere tsc y Node ya disponibles para ejecutar; sin compilador usa la ruta conceptual. Recupera por qué imprimir un resultado no demuestra ausencia de errores de tipos.

## Antes de escribir

Una escuela quiere que dos personas compilen la misma utilidad de notas con las mismas reglas.

- `tsconfig.json` define el proyecto para tsc. JSON es texto con propiedades entre comillas dobles, dos puntos entre nombre y valor, comas entre pares, llaves para un objeto y corchetes para una lista. true y false son booleanos sin comillas; JSON no admite coma final.
- `compilerOptions` reúne reglas: `strict: true` (en TS 6 es el valor por defecto, aquí explícito) activa familia de comprobaciones como strictNullChecks. `noEmitOnError: true` evita emitir si hay errores. No borra archivos producidos antes. `target: "es2020"` y `outDir: "salida"` recuperan opciones del capítulo 10. `module: "nodenext"` y `moduleResolution: "nodenext"` indican cómo generar la salida y localizar módulos según Node moderno; en una carpeta sin package.json de tipo module, los .ts generan CommonJS. Este modo evita la resolución node10 obsoleta en TypeScript 6.0. En el capítulo 10 se mostró CommonJS con opciones de línea de comandos; usa ahora esta configuración. `include` selecciona archivos; no es una barrera que impida incluir módulos importados.
- En una carpeta desechable, fuera de proyectos que declaren type:module, guarda configuración y programa. `tsc --project tsconfig.json` lee las reglas; no añadas un nombre de archivo al comando del proyecto. `tsc --version` informa versión. Comprueba código de salida de tsc (0 éxito); si falla, no uses el JS anterior.
- `strict` no comprueba todas las reglas de negocio. Un número negativo sigue siendo number; necesitas la regla correspondiente. La guarda `n === null` compara exactamente con ausencia; `!n` niega un valor convertido a booleano y también será verdadera para cero. No desactives comprobaciones para silenciar el diagnóstico.

### ¿Por qué y para qué?

Separar la regla de comprobación del programa ayuda a detectar fallos antes de ejecutar, y las pruebas de salidas comprueban lo que los tipos no garantizan.

## Del ejemplo a una hipótesis

**Predice primero:** Predice qué ocurrirá con 0, null y 5 antes de ver el archivo.

<details>
<summary>Ejemplo guiado: contrastar, explicar y modificar</summary>

`tsconfig.json`:
~~~json
{"compilerOptions":{"strict":true,"noEmitOnError":true,"module":"nodenext","moduleResolution":"nodenext","target":"es2020","outDir":"salida"},"include":["main.ts"]}
~~~

`main.ts`:
~~~typescript
function doble(n: number | null): string {
    if (n === null) return "sin dato";
    return String(n * 2);
}
console.log(doble(0));
console.log(doble(null));
console.log(doble(5));
~~~

`String` convierte el resultado numérico en texto, para que ambas ramas devuelvan string. `=== null` distingue ausencia de cero. Ejecuta `tsc --project tsconfig.json`; solo tras éxito, `node salida/main.js`: predice 0, sin dato, 10 en líneas distintas. En copia nueva sustituye la guarda por `if (!n)` ( ! niega el valor lógico, incluye cero): el programa compila pero produce «sin dato» para 0. Restaura y prueba. En otra copia limpia, elimina la guarda por completo: strictNullChecks debe diagnosticar posible null, no se genera salida nueva. Sin tsc no declares ese diagnóstico observado.

![Configuración · tsconfig.json · Comprobación · tsc y estado · Ejecución · Solo si compila](../assets/mapa-11.svg)

</details>

### ¿Cuándo usarlo?

Utiliza un proyecto estricto y contratos de dependencias cuando quieras repetir la compilación y detectar incompatibilidades. No confundas un contrato de tipos con una validación de datos en ejecución.

### Prácticas independientes

Registra predicción antes de consultar ayudas; entrega un archivo o una traza con tus decisiones, pruebas y límites.

#### 1 · Fácil

Prepara tsconfig como el ejemplo y un main.ts con una variable numero:number=3. Imprime numero*2; cambia a numero:number="3". Entrega predicción, configuración y estados de compilación.

**Aceptación:** Distingue número y texto; no ejecutes la salida después del error.

#### 2 · Intermedia

Una función suma 1 a number|null y devuelve texto, usando "ausente" si falta. Evalúa 0, null, 6. Introduce guarda !n y detecta el caso mal clasificado; conserva configuración estricta.

**Aceptación:** Resultados distintos para cero y null, y muestra detección de fallo de negocio aunque compile.

#### 3 · Difícil

Dos archivos regla.ts y uso.ts; regla exporta función importe(precio:number,cantidad:number):number que multiplica; uso importa y prueba (3,0),(3,4). Configura include para ambos y salida separada. Escribe por error en uso importe("3",4); predice compilación y deja de ejecutar. Repara con argumentos del tipo correcto.

**Aceptación:** Centraliza regla, usa proyecto estricto y detecta caso inválido además del cero.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica una decisión, incluye un error plausible y cómo detectarlo.
- 24 h: configura proyecto main.ts con let n:number=8; cambia a "8", distingue resultados previstos.
- 7 días: usa un tipo number|null para 4, 0 y null, suma 2 salvo ausencia.
- 30 días: un proyecto de dos módulos compiló ayer, hoy tiene una asignación incompatible. Explica qué hacer con la salida y cómo verificar tras reparar.

[Ver pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Comprobación editorial 3.2:** diseño, enunciados y fuentes revisados. Consulta [VALIDACION-2026-12-29](../VALIDACION-2026-12-29.md) para distinguir pruebas y límites; validación pedagógica con estudiantes pendiente.

Fuentes: [TSConfig](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html) · [strict](https://www.typescriptlang.org/tsconfig/strict.html) · [TypeScript 6.0](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html).

[← Capítulo 10](10-modulos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12 · Dependencias y tipos declarados](12-dependencias-y-tipos-declarados.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Si falta entorno registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
