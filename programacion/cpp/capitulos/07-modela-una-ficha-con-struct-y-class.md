# 07 · Modela una ficha con struct y class

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-busca-y-ordena-con-la-biblioteca-estandar.md)

En una biblioteca hay un título y una cantidad de ejemplares. El título se puede leer; el número de ejemplares no debe volverse negativo.

## Prepara el terreno

**Antes de comenzar:** Capítulos 04–06, tipos y referencias.

**Recupera sin mirar:** Explica por qué una regla puede romperse si cualquiera cambia un dato. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `struct` y `class` agrupan campos y métodos; `public:` abre acceso público; en `class` sin public el contador es privado; `bool` devuelve true/false; `--` resta uno; objeto se crea mediante tipo y nombre; . llama miembro.

## Antes de seguir

Una ficha y una regla de préstamo no son lo mismo. Tanto `struct` como `class` pueden agrupar datos; la diferencia que aprovechamos es el permiso inicial: el título se puede consultar directamente, pero la clase reserva el contador para su método `prestar`. Con una copia disponible, predice los dos resultados y qué hace cada camino con el contador.

## ¿Por qué?

Cuando cualquier parte del programa puede cambiar un dato, también puede romper sus reglas. Una interfaz corta deja claras las operaciones permitidas.

## ¿Para qué?

struct y class admiten datos y métodos. Sin escribir public o private, struct empieza con acceso público y class con acceso privado.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Usa struct para la ficha de datos y class para los préstamos. El método prestar decide si se puede entregar un ejemplar. Así el contador no se modifica desde main.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Ficha: título → Prestamos: 1 disponible → 1.º sí · 2.º no](../assets/07-recorrido.svg)

</details>

```cpp
#include <iostream>
#include <string>

struct Ficha {
    std::string titulo;
};

class Prestamos {
    int disponibles = 1;
public:
    bool prestar() {
        if (disponibles == 0) return false;
        --disponibles;
        return true;
    }
};

int main() {
    Ficha libro{"Cuentos del Caribe"};
    Prestamos prestamos;
    for (int intento = 0; intento < 2; ++intento) {
        std::cout << libro.titulo << ": "
                  << (prestamos.prestar() ? "prestado" : "sin ejemplares")
                  << '\n';
    }
}
```

## ¿Cuándo usarlo?

Prefiere un struct si agrupas datos sin reglas especiales; usa una clase con datos privados cuando hay una regla que necesitas hacer cumplir. No son dos capacidades incompatibles.

## Modificación guiada

Guarda el ejemplo como ficha.cpp. Compila con `g++ -std=c++17 -Wall -Wextra -pedantic ficha.cpp -o ficha` y ejecuta `./ficha`. Después inicializa disponibles en 2 y prueba tres préstamos.

<details>
<summary>Comprueba tu resultado</summary>

La versión base imprime «prestado» y «sin ejemplares». Con dos ejemplares, los dos primeros intentos se permiten y el tercero se rechaza.

</details>

## Un paso más

Intenta cambiar disponibles desde main en una copia del ejemplo. El compilador no lo permite porque el contador es privado; elimínalo para que vuelva a compilar.

**Fuente de consulta:** [C++ Core Guidelines: datos libres e invariantes](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rc-struct).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Modela dos fichas "Tijera" con cantidades 2 y 5; imprime sus campos.

**Entregable, restricciones y aceptación:** entrega dos fichas con mismo nombre distinto dato. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Diseña un préstamo con 2 disponibles y prueba 3 solicitudes.

**Entregable, restricciones y aceptación:** entrega tres resultados y regla. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Crea contador de 1 plaza con operaciones reservar y liberar.

**Entregable, restricciones y aceptación:** prueba reservar dos veces y liberar una vez, luego reservar; la capacidad máxima debe conservarse. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Ante un rechazo de acceso del compilador, registra miembro citado y lugar de acceso sin forzar cambios de permiso. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Crea dos «Tiza» con cantidades 2 y 4; muestra campos.
- En 7 días: Modela préstamo con una unidad; prueba dos solicitudes y registra ambos estados.
- En 30 días: Con dos plazas reserva tres veces, libera una y reserva otra; demuestra que ningún estado excede 2 ni queda negativo.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Compara tamaño, suma y vacío; Busca sin deduplicar y ordena copia; Rechaza préstamo cuando no hay disponibilidad.

[Evaluación del módulo 2](../EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](05-guarda-una-coleccion-con-vector.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 08](08-cuida-la-duracion-de-tus-objetos-con-raii.md) después de intentar las prácticas.
