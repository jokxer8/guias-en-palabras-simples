# 14 · Objetos, interfaces, MEX y puertos

[← Capítulo 13](13-archivos-agrupacion-y-datos-grandes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 15 · Diagnóstico, rendimiento y buenas prácticas](15-diagnostico-rendimiento-y-buenas-practicas.md)

**Meta:** Explicar estado independiente de un objeto, su interfaz y cuándo una integración externa no es necesaria.

### Antes de continuar

Retoma [funciones](05-funciones-y-ayuda.md), [variables](02-variables-matrices-e-indices.md) y [decisiones](04-decisiones-y-ciclos.md). Crea archivos de laboratorio sin recursos reales. Sin MATLAB, usa una tabla de estados; no instales compiladores.

## Antes de escribir

Dos depósitos de una cafetería tienen capacidades distintas. Una clase reúne datos y operaciones relacionadas. Un objeto es una instancia con sus datos propios. En MATLAB, `classdef` inicia la clase, `properties` declara datos, `methods` agrupa funciones, `end` cierra cada bloque. El archivo se llama como la clase. El constructor (función con el nombre de la clase) produce el objeto inicial. `obj` representa el objeto, el punto selecciona una propiedad o método. En esta clase de valor, un método que modifica un objeto debe devolverlo: asigna el retorno a la variable que quieres actualizar. No presupongas que se modifica por referencia.

Guarda este bloque como `Deposito.m` en la carpeta de práctica:

~~~matlab
classdef Deposito
    properties
        Litros
    end
    methods
        function obj = Deposito(n)
            obj.Litros = n;
        end
        function obj = agregar(obj,n)
            obj.Litros = obj.Litros + n;
        end
    end
end
~~~

**Por qué y para qué:** la interfaz de un objeto es lo que otros programas pueden usar (constructor, datos y métodos permitidos); no es necesariamente una ventana gráfica. Una interfaz gráfica puede recibir la entrada de una persona, mientras que una API o función intercambia datos con otro código. MEX permite llamar desde MATLAB a código compilado, lo cual requiere herramientas compatibles; no lo necesitamos para sumar. Un puerto de comunicación conecta programas o dispositivos mediante un protocolo; no abras puertos ni conectes equipos para estos ejercicios. Un giro importante: primero verifica la lógica local antes de integrar recursos externos.

## Del ejemplo a una hipótesis

**Predice primero:** Si dos objetos empiezan en 4 y 10, ¿qué cambia al agregar 3 únicamente al primero?

<details>
<summary>Ejemplo guiado: explicar y modificar</summary>

~~~matlab
a = Deposito(4);
b = Deposito(10);
a = a.agregar(3);
disp(a.Litros)
disp(b.Litros)
~~~

La salida prevista es 7 y 10. Si quitas la asignación a =, a conserva 4, porque es clase de valor. Reponla y verifica 7. Si aparece nombre de clase no reconocido, revisa el nombre exacto de Deposito.m y la carpeta antes de alterar código. Usa clase cuando quieras asociar varias operaciones con un estado; una función basta para un cálculo sin estado. Este modelo deliberadamente no valida límites físicos: usa solo números no negativos en el laboratorio.

![Objetos, interfaces, MEX y puertos: Clase — Datos y métodos · Instancias — Estados distintos · Interfaz — Acciones permitidas](../assets/mapa-14.svg)

</details>

### Prácticas independientes

Anota predicción antes de consultar ayuda; entrega una traza con datos, decisiones, pruebas y limitaciones.

#### 1 · Fácil

Con Deposito.m crea x=Deposito(11), y=Deposito(2). Agrega 5 a y. Compara con omitir la asignación.

**Aceptación:** Traza ambos objetos y explica qué pierde el retorno.

#### 2 · Intermedia

Construye un medidor con dos depósitos, 3 y 7 litros. Agrega 2 al primero y 4 al segundo. Luego agrega 0 al primero y 1 al segundo.

**Aceptación:** Reporta cuatro estados, demuestra que no mezclas objetos y calcula total final.

#### 3 · Difícil

Un operador agrega 6 al depósito de 2; otro agrega 1 al de 9. Después quiere ver los litros desde una pantalla. Decide si usar clase, interfaz de pantalla, MEX o un puerto para resolver primero la lógica; explica qué datos saldrían y cuál sería una prueba que evita mezclar estados.

**Aceptación:** Separa cálculo de presentación y de integración externa; justifica por qué no conectar ni compilar nada.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: identifica un defecto que tus datos detectan y cómo restauraste la condición.
- 24 h: objetos 1 y 9, agrega 4 al primero.
- 7 días: objeto 6, llama agregar(2) sin reasignar; diagnostica.
- 30 días: objetos 5 y 3, suma 1 y 7; decide cómo mostrar ambos sin comunicación externa.

[Ver pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Módulo 4:** al terminar 15, accede a la [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-4). Resuelve tus repasos individuales desde ahora; el reloj del módulo comienza al cerrarlo.

**Comprobación editorial 3.2:** consulta [evidencia de la tanda](../VALIDACION-2026-12-30.md) para distinguir diseño, pruebas y límites; validación con estudiantes pendiente.

Fuentes: [classdef](https://www.mathworks.com/help/matlab/ref/classdef.html) · [clases de valor y handle](https://www.mathworks.com/help/matlab/matlab_oop/value-classes.html) · [MEX](https://www.mathworks.com/help/matlab/call-mex-files-1.html).

[← Capítulo 13](13-archivos-agrupacion-y-datos-grandes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 15 · Diagnóstico, rendimiento y buenas prácticas](15-diagnostico-rendimiento-y-buenas-practicas.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra ejecución pendiente aparte. [Rúbrica acumulativa](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) para el módulo.
