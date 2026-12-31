# 13 · Compilación y panorama web

[← Capítulo 12](12-dependencias-y-tipos-declarados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 14 · Decoradores y mixins](14-decoradores-y-mixins.md)

**Meta:** Separar comprobación de tipos, proceso de empaquetado y resultado visible en una página.

### Antes de continuar

Retoma [funciones](05-funciones-y-retorno.md), [módulos](10-modulos.md) y [tsconfig](11-configuracion-tsc-y-tsconfig-estricto.md). Usa una carpeta desechable, tsc ya instalado y navegador si están disponibles. Sin ellos razona y registra el entorno pendiente.

## Antes de escribir

Una página informa plazas libres en un taller. El navegador entiende JavaScript, no las anotaciones TypeScript del archivo fuente. `tsc` verifica tipos y emite JavaScript; un empaquetador (bundler) puede reunir módulos y recursos para publicar una aplicación. Son tareas diferentes; compilar no garantiza que una pantalla muestre el valor correcto.

HTML describe elementos. `<!doctype html>` identifica HTML moderno; `<html lang="es">` declara el idioma, y `<body>` contiene la parte visible. `<p id="salida"></p>` es un párrafo vacío con identificador (id); las etiquetas cierran con /; `<script type="module" src="./main.js"></script>` enlaza un módulo JavaScript relativo a la página. Para este ejemplo crea `index.html`:

~~~html
<!doctype html>
<html lang="es">
<body>
<p id="salida"></p>
<script type="module" src="./main.js"></script>
</body>
</html>
~~~

`document.getElementById("salida")` pide el elemento con ese identificador; puede devolver null si no existe. `textContent` es el texto del elemento, no interpreta HTML. `String` convierte un número en texto. Usa una condición de null antes de acceder. Guarda el ejemplo como main.ts, ejecuta en esa carpeta `tsc --strict --noEmitOnError --target ES2020 --module ES2020 main.ts` para generar main.js. `--strict` activa comprobaciones más exigentes; `--noEmitOnError` impide emitir archivos si se detectan errores; `--target ES2020` fija el nivel de JavaScript de salida y `--module ES2020` selecciona módulos estándar. Para abrir módulos locales, utiliza un servidor de desarrollo local ya disponible y autorizado, no publiques ni expongas puertos; si no tienes servidor, usa el recorrido conceptual. Solo el navegador proporciona document; Node no es un navegador.

**Por qué y para qué:** modularizar separa cálculos y presentación. Para proyectos grandes herramientas de desarrollo y bundlers gestionan módulos y recursos; el compilador sigue comprobando tipos. RequireJS, AngularJS y SystemJS aparecen en documentación histórica; no son requisitos de este ejemplo ni recomendaciones automáticas para nuevos proyectos.

## Del ejemplo a una hipótesis

**Predice primero:** Si capacidad=10 y ocupadas=6, ¿qué verá el usuario? ¿Qué pasa si no existe el párrafo?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
function libres(capacidad: number, ocupadas: number): number {
    return capacidad - ocupadas;
}
const destino = document.getElementById("salida");
if (destino !== null) {
    destino.textContent = String(libres(10, 6));
}
~~~

El párrafo muestra 4; si no existe, no se escribe y la condición evita acceder a null. Cambia 6 por 10: muestra 0, que no es ausencia del elemento. Cambia el id por "resultado" sin tocar HTML: no aparece 4 aunque el cálculo sea correcto. Restaura ambos. Si el compilador falla, no abras un main.js antiguo, revisa diagnóstico y vuelve a generar. Si el archivo no carga, verifica ruta y consola; si carga pero no escribe, compara identificadores. Usa esta separación en una página pequeña; no elijas un framework por el solo hecho de usar TypeScript.

![Compilación y panorama web: Fuente TS — Comprobar tipos · Archivo JS — Cargar módulo · Página — Texto y DOM](../assets/mapa-13.svg)

</details>

### Prácticas independientes

Anota predicción antes de consultar ayuda; entrega una traza con datos, decisiones, pruebas y limitaciones.

#### 1 · Fácil

Capacidad 15, ocupadas 8. Cambia valores de libres; conserva el id. Predice, compila si tienes entorno y compara con capacidad 8 y ocupadas 8.

**Aceptación:** Entrega ambos textos y distingue cero de ausencia.

#### 2 · Intermedia

Con capacidad 12 y ocupadas 3 cambia exclusivamente el id del HTML a cupo. Conserva main.ts. Después corrige una sola referencia.

**Aceptación:** Explica por qué compilar no detecta discrepancia del id, y recupera texto previsto.

#### 3 · Difícil

Trabajas con copia limpia de los dos archivos: (7,2) y (2,2). Prueba tipo incorrecto cambiando ocupadas a texto "2"; luego restaura y usa id inexistente. Propón diagnóstico separado de tipo, ruta o id y comportamiento.

**Aceptación:** Distingue fallo estático, salida obsoleta y resultado de pantalla; no abrir archivo viejo si falla.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica un defecto que tus datos detectan y cómo restauraste la condición.
- 24 h: (9,4), elemento existe; predice texto.
- 7 días: (5,5) y elemento ausente; explica por qué no es igual a mostrar cero.
- 30 días: cargó correctamente main.js, (11,3), pero id "salida" no coincide con "total"; identifica la capa y corrige.

[Ver pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Módulo 4:** al terminar 15, accede a la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4). Resuelve tus repasos individuales desde ahora; el reloj del módulo comienza al cerrarlo.

**Comprobación editorial 3.2:** consulta [evidencia de la tanda](../VALIDACION-2026-12-30.md) para distinguir diseño, pruebas y límites; validación con estudiantes pendiente.

Fuentes: [opciones del compilador](https://www.typescriptlang.org/docs/handbook/modules/guides/choosing-compiler-options.html) · [noEmitOnError](https://www.typescriptlang.org/tsconfig/noEmitOnError.html) · [DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document/getElementById).

[← Capítulo 12](12-dependencias-y-tipos-declarados.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 14 · Decoradores y mixins](14-decoradores-y-mixins.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
