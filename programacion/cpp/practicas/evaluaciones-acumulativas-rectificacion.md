# C++ · Rectifica las evaluaciones acumulativas

[Enunciados](../EVALUACIONES-ACUMULATIVAS.md)

Compara después de intentar. Las propuestas incluyen modelos y estrategias de comprobación. Consulta la [evidencia técnica](../VALIDACION-3.1.md) para conocer qué casos se ejecutaron realmente y qué sigue pendiente.

<a id="modulo-1"></a>

## 01–04

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Revisar capítulo 04](../capitulos/04-divide-tareas-en-funciones-y-usa-referencias.md).

Define `int minutos(int sesiones) { return sesiones * 15; }` y `void acumular(int& total, int cantidad) { total += cantidad; }`. Inicializa el acumulador en cero, recorre sesiones numeradas desde 1 y suma 15 por vuelta; imprime clasificación después del recorrido usando `>= 45`. Para 0, 2, 3 y 4 sesiones, los totales son 0,30,45,60; los dos últimos son extensos. La variante de > falla exactamente en 45. Si acumulador no coincide con el retorno, revisa las dos rutas por separado: no es lo mismo pasar un entero que una referencia.

### Implementación de referencia del módulo 1

~~~cpp
#include <iostream>

int minutos(int sesiones) {
    return sesiones * 15;
}

void acumular(int& total, int cantidad) {
    total += cantidad;
}

void prueba(int sesiones) {
    int total = 0;
    for (int i = 1; i <= sesiones; ++i) {
        std::cout << "Sesion " << i << '\n';
        acumular(total, 15);
    }
    std::cout << minutos(sesiones) << ' ' << total << ' ';
    if (total >= 45) {
        std::cout << "Extensa\n";
    } else {
        std::cout << "Breve\n";
    }
}

int main() {
    prueba(0);
    prueba(2);
    prueba(3);
    prueba(4);
}
~~~

La tabla de resultados exige que los dos totales sean iguales. Si la función acumular recibe `int total` en vez de referencia, modifica solo una copia; el caso de dos sesiones detectará 30 y 0, no dos totales iguales.

<a id="modulo-2"></a>

## 05–07

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Revisar capítulo 07](../capitulos/07-modela-una-ficha-con-struct-y-class.md).

Busca antes de modificar: `std::find(titulos.begin(), titulos.end(), objetivo) != titulos.end()`. Llave existe y Nivel no. Copia el vector y llama `std::sort` sobre la copia: Brocha, Llave, Martillo, sin cambiar Martillo, Llave, Brocha. Una ficha puede ser `struct Ficha { std::string nombre; };`. La clase contiene un entero privado iniciado en 1; su método público verifica si es cero, rechaza en ese caso y disminuye solo si hay unidad. Primer préstamo válido, segundo rechazado; si se repite "Llave", la copia ordenada mantiene las dos Llaves, y la búsqueda no añade una fila. Una implementación que elimina duplicados da tamaño 3 en lugar de 4. Si la salida tiene dos préstamos válidos, examina el estado antes de cada llamada.

### Implementación de referencia del módulo 2

La biblioteca estándar permite buscar con `find` y ordenar con `sort` (capítulo 06). Copiar el vector antes de ordenar es parte de la prueba. `const std::vector<std::string>&` permite leer el catálogo sin modificarlo; la clase tiene un estado privado, como en el capítulo 07. Se hace una segunda prueba de catálogo con la palabra Llave repetida.

<!-- modelo-critico:cpp-modulo-2:catalogo.cpp -->
~~~cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Ficha {
    std::string nombre;
};

class Prestamo {
    int disponibles = 1;
public:
    bool solicitar() {
        if (disponibles == 0) return false;
        --disponibles;
        return true;
    }
};

void mostrar(const std::vector<std::string>& datos) {
    for (const auto& nombre : datos) std::cout << nombre << ' ';
    std::cout << '\n';
}

int main() {
    std::vector<std::string> titulos{"Martillo", "Llave", "Brocha"};
    const std::string objetivo = "Llave";
    if (std::find(titulos.begin(), titulos.end(), objetivo) != titulos.end()) {
        Ficha ficha{objetivo};
        std::cout << "Ficha: " << ficha.nombre << '\n';
    }
    if (std::find(titulos.begin(), titulos.end(), "Nivel") == titulos.end())
        std::cout << "Nivel: ausente\n";

    std::vector<std::string> ordenados = titulos;
    std::sort(ordenados.begin(), ordenados.end());
    std::cout << "Original: ";
    mostrar(titulos);
    std::cout << "Orden: ";
    mostrar(ordenados);

    Prestamo prestamo;
    std::cout << (prestamo.solicitar() ? "Aceptado" : "Rechazado") << '\n';
    std::cout << (prestamo.solicitar() ? "Aceptado" : "Rechazado") << '\n';

    titulos.push_back("Llave");
    ordenados = titulos;
    std::sort(ordenados.begin(), ordenados.end());
    std::cout << "Original repetido: ";
    mostrar(titulos);
    std::cout << "Orden repetido: ";
    mostrar(ordenados);
}
~~~

Compila con `g++ -std=c++17 -Wall -Wextra -Wpedantic catalogo.cpp -o catalogo` y ejecuta `./catalogo`. Llave tiene ficha, Nivel está ausente. Original Martillo/Llave/Brocha se conserva, la copia ordenada es Brocha/Llave/Martillo. Se acepta una sola solicitud. Al agregar la segunda Llave, la copia ordenada debe contener cuatro entradas: Brocha/Llave/Llave/Martillo. Si ordenas directamente el vector original, la lista ordenada puede ser correcta pero el control del original falla. Si eliminas un duplicado, falla la segunda lista aunque la búsqueda aún encuentre Llave.

<a id="modulo-3"></a>

## 08–10

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Revisar capítulo 10](../capitulos/10-lee-archivos-y-trata-errores.md).

Declara en .hpp la función que recibe la ruta y obtiene el resultado o estado; define en .cpp la apertura de ifstream y el recorrido. Devuelve un estado distinto cuando apertura o lectura fallan. Main llama a la función y comunica resultado. El archivo de tres líneas contiene dos títulos no vacíos; la última línea cuenta aunque no tenga salto final. Archivo vacío es éxito con 0; archivo ausente es error. Verifica `entrada.bad()` y `entrada.eof()` después del bucle. Compila ambas fuentes con g++ -std=c++17 y revisa el primer error; no cambies la forma de la función al reparar el enlace.

Para la nota, usa ofstream en una ruta de prueba elegida y verifica su estado, escribe, usa flush y verifica de nuevo. Al salir del alcance se cierra; esto no demuestra durabilidad física. Si falla apertura (p. ej., un directorio), no informes guardado correcto. Contar todas las líneas daría tres, no dos; devolver 0 en error de apertura ocultaría archivo ausente. Registra la diferencia entre el estado de lectura y el de escritura.


### Implementación de referencia del módulo 3

Utiliza tres archivos en una carpeta nueva. El encabezado declara la función y la implementación usa un flujo de archivo que se libera al salir de su alcance (RAII). `unsigned&` permite devolver el conteo al llamante; el valor retornado por la función es el estado de lectura. Si el archivo no se abre o se interrumpe la lectura, no se escribe una nota. `argc == 3` significa programa más dos argumentos; argv[1] identifica entrada y argv[2] la nota, en el orden indicado. `close()` cierra el flujo; revisamos si sigue en estado correcto tras escribir, vaciar el búfer y cerrar, como continuación del capítulo 08. Escribe únicamente en un destino nuevo de prueba, sin otros procesos usando esa carpeta. C++17 no ofrece apertura exclusiva portable con `ofstream`; este ejercicio no promete impedir una colisión concurrente, así que exige una ruta reservada de laboratorio y no usa documentos reales.

**lecturas.hpp**

<!-- modelo-critico:cpp-modulo-3:lecturas.hpp -->
~~~cpp
#ifndef LECTURAS_HPP
#define LECTURAS_HPP
int contar(const char* ruta, unsigned& total);
#endif
~~~

**lecturas.cpp**

<!-- modelo-critico:cpp-modulo-3:lecturas.cpp -->
~~~cpp
#include "lecturas.hpp"
#include <fstream>
#include <string>

int contar(const char* ruta, unsigned& total) {
    std::ifstream entrada(ruta);
    if (!entrada) return 1;
    total = 0;
    std::string linea;
    while (std::getline(entrada, linea)) {
        if (linea.empty()) continue;
        ++total;
    }
    if (entrada.bad() || !entrada.eof()) return 3;
    return 0;
}
~~~

**main.cpp**

<!-- modelo-critico:cpp-modulo-3:main.cpp -->
~~~cpp
#include "lecturas.hpp"
#include <fstream>
#include <iostream>

int main(int argc, char* argv[]) {
    if (argc != 3) {
        std::cerr << "Indica entrada y destino nuevos\n";
        return 2;
    }
    unsigned total = 0;
    int estado = contar(argv[1], total);
    if (estado != 0) {
        std::cerr << "Error de lectura: " << estado << '\n';
        return estado;
    }

    std::ifstream anterior(argv[2]);
    if (anterior) {
        std::cerr << "Destino existente accesible: no se modifica\n";
        return 4;
    }
    std::ofstream salida(argv[2]);
    if (!salida) {
        std::cerr << "No se pudo abrir el destino\n";
        return 4;
    }
    salida << "Lecturas: " << total << '\n';
    salida.flush();
    if (!salida) return 5;
    salida.close();
    if (!salida) return 5;
    std::cout << "Lecturas: " << total << '\n';
    return 0;
}
~~~

Compila con `g++ -std=c++17 -Wall -Wextra -Wpedantic main.cpp lecturas.cpp -o informe`. Emplea `./informe lecturas.txt nota.txt` en cada carpeta. La primera tiene Mar, una línea vacía y Costa sin salto al final: salida Lecturas: 2 y nota con ese contenido. Con un archivo de cero bytes: Lecturas: 0. Con entrada ausente: error 1 y ninguna nota. Si nota.txt es una carpeta, se informa error 4, no éxito. Si es un archivo existente legible, también se rechaza y queda intacto. La prueba de preexistencia detecta un archivo accesible; no demuestra exclusividad ni seguridad en una ruta compartida. Verifica antes el destino y usa carpetas independientes. `close()` explícito permite comprobar error de cierre; el destructor libera el recurso en los retornos anticipados. Omitir `linea.empty()` produciría tres, y devolver cero al fallar apertura ocultaría el caso de archivo ausente.
