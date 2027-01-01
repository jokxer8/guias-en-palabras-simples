# 17 · Prácticas intermedias

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)

**Meta:** Combinar contratos de objetos, funciones y genéricos conservando cero y ausencia como estados distintos.

### Antes de continuar

Retoma [interfaces](06-objetos-e-interfaces.md), [clases](07-clases-y-composicion.md), [genéricos](08-genericos.md), [módulos](10-modulos.md) y [pruebas](15-depuracion-y-pruebas.md). Resuelve en una carpeta de práctica; si falta entorno, documenta tus predicciones sin afirmar ejecución.

## Antes de escribir

Una biblioteca registra préstamos. La interfaz define las propiedades requeridas; una unión permite un número o null; null indica dato desconocido, no equivale a cero. Recupera comparaciones estrictas del 04, funciones del 05 e interfaces del 06. `:` anota tipos, `|` indica alternativas, las llaves agrupan campos o instrucciones. Si una regla recibe una ficha, no necesita cambiarla para devolver un resultado. Prueba en Playground o tsc existente, y distingue ejecución JavaScript de comprobación estática.

## Del ejemplo a una hipótesis

**Predice primero:** Una ficha tiene días pendientes 0, otra null y otra 5. Predice el texto.

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~typescript
interface Ficha { dias: number | null }
function etiqueta(f: Ficha): string {
    if (f.dias === null) return "pendiente de dato";
    return String(f.dias);
}
console.log(etiqueta({dias: 0}));
console.log(etiqueta({dias: null}));
console.log(etiqueta({dias: 5}));
~~~

0, pendiente de dato, 5. Si sustituyes la comparación por !f.dias, 0 se vuelve ausencia. Corrige antes de comprobar compilación. El tipo es un contrato durante desarrollo, no comprueba por sí mismo datos externos.

![Prácticas intermedias: Contrato — Interfaz y unión · Decisión — Cero no es null · Prueba — Dos objetos](../assets/mapa-17.svg)

</details>

### Prácticas independientes

Anota predicción y razonamiento antes de consultar ayuda; registra ejecución real o pendiente.

#### 1 · Fácil

**Clasifica ficha.** Define interfaz Reserva con plazas:number|null. Función retorna 'sin confirmar' si null, 'llena' si 0 y 'disponible' si 3 o 6. Las plazas son enteros no negativos o null.

**Aceptación:** Ensaya null,0,3,6; entrega tipo y cuatro salidas, sin modificar la ficha.

#### 2 · Intermedia

**Conserva tipos.** Construye función genérica primero<T>(a:T[]):T|null que devuelve primer elemento o null cuando el array está vacío. Prueba [0,4], ['A','B'], [] como number[].

**Aceptación:** Describe salidas y tipos de retorno; prueba que no pierdes el cero; no uses any.

#### 3 · Difícil

**Separa responsabilidades.** Implementa clase Tarifa con constructor precio:number y método importe(unidades:number):number; crea dos instancias con precios 4 y 7. Calcula ambas para 0 y 3, luego crea otra instancia precio 9.

**Aceptación:** Entrega seis valores y explica cómo detectas un precio compartido indebidamente.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica qué caso revela cada defecto y qué evidencia falta.
- 24 h: etiqueta fichas 0,null,2.
- 7 días: primero<number> con [],[0,1],[3]; distingue retorno.
- 30 días: dos tarifas 5 y 8 con 2 unidades; después llama primera con 0.

[Ver pistas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

**Práctica final intermedia:** integra competencias anteriores. Si falta evidencia, retorna a la lección indicada; continúa a 18 después de tu intento.

**Comprobación editorial 3.2:** [registro de evidencia](../VALIDACION-2027-01-01.md); evaluación de estudiantes pendiente.

Fuentes: [Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html) · [Generics](https://www.typescriptlang.org/docs/handbook/2/generics.html) · [Classes](https://www.typescriptlang.org/docs/handbook/2/classes.html).

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 18 · Prácticas avanzadas](18-practicas-avanzadas.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
