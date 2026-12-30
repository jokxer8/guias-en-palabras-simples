# 12 · Dependencias y tipos declarados

[← Capítulo 11](11-configuracion-tsc-y-tsconfig-estricto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 13 · Compilación y panorama web](13-compilacion-y-panorama-web.md)

**Meta:** Comparar contrato de tipos y comportamiento de una dependencia JavaScript local antes de confiar en ella.

### Antes de continuar

Retoma [funciones](05-funciones-y-retorno.md), [módulos](10-modulos.md) y [configuración](11-configuracion-tsc-y-tsconfig-estricto.md). Necesitas tsc y Node autorizados para comprobar todo. No instales paquetes. Recupera qué hace exportar una función y qué significa un parámetro number.

## Antes de escribir

Imagina que una compañera comparte una función JavaScript para estimar minutos de trabajo. La quieres importar en TypeScript. La dependencia es código que tu programa necesita; su declaración de tipos describe las entradas y salidas, pero no implementa la regla.

- Un archivo `.d.ts` declara tipos sin cuerpo ejecutable. `export function estimar(tareas:number):number;` usa la firma que ya conoces, termina en punto y coma en vez de llaves porque no contiene instrucciones. TypeScript coteja al consumidor con ese contrato. No verifica automáticamente la implementación JavaScript contra una declaración manual.
- Una dependencia real puede traer tipos integrados o declaraciones separadas (por ejemplo @types, nombre convencional de paquetes de definiciones). Lee documentación, versiones, licencia y origen antes de instalar; aquí usaremos solo archivos propios. package.json describe metadatos y dependencias, un archivo de bloqueo fija versiones resueltas; no los necesitas para este ejemplo local.
- Preparación: crea carpeta vacía fuera de package.json con type:module. Dentro, `lib` para JavaScript y declaración, `src` para consumidor. `rootDir: "src"` hace que main.ts se emita como salida/main.js; ambas carpetas src y salida son hermanas de lib. `../` sube una carpeta, por eso el import funciona tanto desde src como salida. La extensión .js indica el archivo de ejecución y tsc puede resolver la declaración .d.ts del mismo nombre.
- `exports.estimar = function(tareas) {...};` es una función JavaScript asignada a la propiedad estimar del objeto exports en CommonJS. La declaración usa export TypeScript; ambas deben concordar. Conserva nodenext para la resolución de archivos en Node moderno, como en el capítulo 11. No nombres el archivo .d.ts como si fuera un programa Node.

### ¿Por qué y para qué?

Separar la regla de comprobación del programa ayuda a detectar fallos antes de ejecutar, y las pruebas de salidas comprueban lo que los tipos no garantizan.

## Del ejemplo a una hipótesis

**Predice primero:** Predice para 0 y 3 tareas; cada tarea cuesta 5 minutos.

<details>
<summary>Ejemplo guiado: contrastar, explicar y modificar</summary>

`lib/tiempo.js`:
~~~javascript
exports.estimar = function(tareas) {
    return tareas * 5;
};
~~~

`lib/tiempo.d.ts`:
~~~typescript
export function estimar(tareas:number):number;
~~~

`src/main.ts`:
~~~typescript
import { estimar } from "../lib/tiempo.js";
console.log(estimar(0));
console.log(estimar(3));
~~~

`tsconfig.json`:
~~~json
{"compilerOptions":{"strict":true,"noEmitOnError":true,"module":"nodenext","moduleResolution":"nodenext","target":"es2020","rootDir":"src","outDir":"salida"},"include":["src/main.ts"]}
~~~

Compila con `tsc --project tsconfig.json` y tras éxito usa `node salida/main.js`: 0 y 15. Cambia el consumidor a estimar("3") en una copia limpia: diagnóstico previsto por contrato. Restaura. Ahora cambia implementación JS a retornar tareas*4, sin tocar .d.ts. El tipo sigue siendo number, pero 3 da 12: prueba de comportamiento detecta regla errónea. Restaura 5. Una declaración no garantiza corrección ni reemplaza pruebas.

![Implementación · tiempo.js · Contrato · tiempo.d.ts · Consumidor · Tipos y resultados](../assets/mapa-12.svg)

</details>

### ¿Cuándo usarlo?

Utiliza un proyecto estricto y contratos de dependencias cuando quieras repetir la compilación y detectar incompatibilidades. No confundas un contrato de tipos con una validación de datos en ejecución.

### Prácticas independientes

Registra predicción antes de consultar ayudas; entrega un archivo o una traza con tus decisiones, pruebas y límites.

#### 1 · Fácil

Crea lib/doble.js que exporta doble(n) y devuelve n*2, lib/doble.d.ts con una firma numérica, y src/main.ts que importa y prueba 0 y 4. Reutiliza configuración de ejemplo.

**Aceptación:** Separa contrato de implementación; salida prevista 0 y otra positiva, caso de texto diagnosticable.

#### 2 · Intermedia

Una biblioteca local lib/cuota.js exporta cuota(cantidad) que retorna 4*cantidad+2; declara firma, crea consumidor para 0,2,5. Prueba una implementación defectuosa que omite +2 sin modificar firma.

**Aceptación:** Detecta fallo aunque los tipos sean correctos; incluye 0 y cantidades distintas.

#### 3 · Difícil

Una biblioteca lib/resta.js exporta restante(total,usado) que retorna total-usado; diseña declaración y consumidor para (10,3),(5,5),(3,5). Alguien cambia la declaración para que usado sea string; detecta incompatibilidad con llamadas número, restaura. Otra persona cambia implementación a total+usado; prueba ambas variantes.

**Aceptación:** Diferencia contrato defectuoso y regla defectuosa, restaura ambos; no uses coerción para esconderlos.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica una decisión, incluye un error plausible y cómo detectarlo.
- 24 h: exporta triple(n) desde JS, declara firma y usa 0,3.
- 7 días: una función local suma 6 a n; compara 0,7 con mutante que suma 4.
- 30 días: una declaración promete number pero implementación devuelve texto. Diseña caso para notar tipo real y explica qué revisión harías antes de usarla.

[Ver pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

### Cierre del módulo 3

Resuelve [la evaluación acumulativa del módulo 3](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3) sin abrir la rectificación. Demuestra capacidades de los capítulos 09–12, registra ayuda y límites del entorno. Usa la rúbrica de 100 puntos: umbral orientativo 80 y todos los requisitos esenciales; si falla alguno, refuerza desde el capítulo 09. Los repasos acumulativos empiezan después de este cierre. Continúa con [el capítulo 13](13-compilacion-y-panorama-web.md) cuando puedas resolver.

**Comprobación editorial 3.2:** diseño, enunciados y fuentes revisados. Consulta [VALIDACION-2026-12-29](../VALIDACION-2026-12-29.md) para distinguir pruebas y límites; validación pedagógica con estudiantes pendiente.

Fuentes: [Declaraciones](https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html) · [Módulos](https://www.typescriptlang.org/docs/handbook/2/modules.html).

[← Capítulo 11](11-configuracion-tsc-y-tsconfig-estricto.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 13 · Compilación y panorama web](13-compilacion-y-panorama-web.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Si falta entorno registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
