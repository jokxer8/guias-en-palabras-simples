# 08 · Cuida la duración de tus objetos con RAII

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-modela-una-ficha-con-struct-y-class.md) · [Siguiente →](09-separa-el-programa-en-archivos.md)

Vas a guardar una nota de práctica. Quieres que el archivo se cierre incluso si decides salir antes de la función.

## Antes de seguir

RAII liga el cuidado de un recurso a la vida de un objeto. Al salir de la función, el objeto local `std::ofstream` se destruye y cierra el archivo; ese cierre también ocurre si hay un `return` temprano. Separa ese hecho de otro: cerrar un archivo no significa que se haya escrito una nota en él. Predice qué encontrará la lectura cuando no escribas.

## ¿Por qué?

Es fácil olvidar el cierre de un archivo cuando hay varias salidas. El objeto que administra el archivo puede encargarse de liberarlo.

## ¿Para qué?

RAII vincula un recurso con la vida de un objeto. std::ofstream gestiona un archivo abierto y lo cierra cuando se destruye.

## ¿Cómo?

El flujo de salida pertenece a guardar. Si la función retorna antes, el objeto local se destruye igualmente. Usa una carpeta de práctica vacía: el ejemplo sobrescribe nota-raii.txt si ya existe. Se comprueba también la escritura mediante flush; esto no es una garantía de persistencia física ni verifica posibles errores del cierre implícito.

![Abre el archivo → Escribe o retorna → Se destruye → se cierra](../assets/08-recorrido.svg)

```cpp
#include <fstream>
#include <iostream>
#include <string>

bool guardar(bool escribir) {
    std::ofstream salida("nota-raii.txt");
    if (!salida) return false;
    if (!escribir) return true;
    salida << "Prueba RAII\n";
    salida.flush();
    return static_cast<bool>(salida);
}

int main(int argc, char*[]) {
    if (!guardar(argc == 1)) {
        std::cerr << "No se pudo guardar el archivo.\n";
        return 1;
    }
    std::ifstream entrada("nota-raii.txt");
    if (!entrada) return 1;
    std::string linea;
    if (std::getline(entrada, linea)) {
        std::cout << "Leído: " << linea << '\n';
    } else if (entrada.eof() && !entrada.bad()) {
        std::cout << "Archivo vacío\n";
    } else {
        return 1;
    }
}
```

## ¿Cuándo usarlo?

Cuando un recurso tiene apertura y cierre: archivos, memoria administrada por contenedores o candados del programa. Busca primero las clases de la biblioteca que ya gestionan ese recurso.

## Práctica: comprueba el resultado

En una carpeta de prueba, guarda como nota.cpp y compila con `g++ -std=c++17 -Wall -Wextra -pedantic nota.cpp -o nota`. Ejecuta `./nota` y después `./nota sin-texto`. El argumento solo activa la salida anticipada.

<details>
<summary>Comprueba tu resultado</summary>

Sin argumento: «Leído: Prueba RAII». Con argumento: «Archivo vacío». El archivo se crea o se vacía al abrirse y se cierra incluso en ese retorno temprano.

</details>

## Un paso más

En un sistema real que necesita saber si el cierre falló, haz close explícito y comprueba el estado; el destructor sigue siendo un respaldo para otros caminos.

**Fuente de consulta:** [C++ Core Guidelines: gestión automática de recursos](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii).
