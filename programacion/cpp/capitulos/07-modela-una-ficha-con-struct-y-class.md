# 07 · Modela una ficha con struct y class

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](06-busca-y-ordena-con-la-biblioteca-estandar.md) · [Siguiente →](08-cuida-la-duracion-de-tus-objetos-con-raii.md)

En una biblioteca hay un título y una cantidad de ejemplares. El título se puede leer; el número de ejemplares no debe volverse negativo.

## Antes de seguir

Una ficha y una regla de préstamo no son lo mismo. Tanto `struct` como `class` pueden agrupar datos; la diferencia que aprovechamos es el permiso inicial: el título se puede consultar directamente, pero la clase reserva el contador para su método `prestar`. Con una copia disponible, predice los dos resultados y qué hace cada camino con el contador.

## ¿Por qué?

Cuando cualquier parte del programa puede cambiar un dato, también puede romper sus reglas. Una interfaz corta deja claras las operaciones permitidas.

## ¿Para qué?

struct y class admiten datos y métodos. Sin escribir public o private, struct empieza con acceso público y class con acceso privado.

## ¿Cómo?

Usa struct para la ficha de datos y class para los préstamos. El método prestar decide si se puede entregar un ejemplar. Así el contador no se modifica desde main.

![Ficha: título → Prestamos: 1 disponible → 1.º sí · 2.º no](../assets/07-recorrido.svg)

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

## Práctica: comprueba el resultado

Guarda el ejemplo como ficha.cpp. Compila con `g++ -std=c++17 -Wall -Wextra -pedantic ficha.cpp -o ficha` y ejecuta `./ficha`. Después inicializa disponibles en 2 y prueba tres préstamos.

<details>
<summary>Comprueba tu resultado</summary>

La versión base imprime «prestado» y «sin ejemplares». Con dos ejemplares, los dos primeros intentos se permiten y el tercero se rechaza.

</details>

## Un paso más

Intenta cambiar disponibles desde main en una copia del ejemplo. El compilador no lo permite porque el contador es privado; elimínalo para que vuelva a compilar.

**Fuente de consulta:** [C++ Core Guidelines: datos libres e invariantes](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rc-struct).
