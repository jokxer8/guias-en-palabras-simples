# 10 · Lee archivos y trata los errores

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-separa-el-programa-en-archivos.md) · [Siguiente →](11-practicas-faciles-explica-y-modifica-un-programa.md)

## Antes de seguir

`std::ifstream` abre un archivo para leerlo y `std::getline` intenta obtener la próxima línea. Un archivo abierto sin líneas no equivale a un archivo que nunca pudiste abrir. Usa lo aprendido de RAII: la clase se encarga de cerrar. Predice un resultado distinto para cada caso antes de mirar las instrucciones.

## ¿Por qué?

Un catálogo vacío y un archivo que no se pudo abrir no significan lo mismo.

## ¿Para qué?

Para distinguir qué leyó el programa y qué error debe avisar antes de presentar resultados.

## ¿Cómo?

Abre el archivo con `std::ifstream` y verifica la apertura. Lee línea a línea con `std::getline`; al salir, `bad()` o terminar sin llegar al fin indican un fallo de lectura. Las líneas vacías se omiten por decisión del ejemplo. RAII cierra el archivo al acabar.

![¿Se abrió el archivo? → Sí: lee líneas → Fin normal: muestra total → Fallo: avisa; no confirma el total](../assets/10-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos. Los archivos de muestra son [lecturas.txt](../ejemplos/10/lecturas.txt) y [vacio.txt](../ejemplos/10/vacio.txt).

**[main.cpp](../ejemplos/10/main.cpp)**

```cpp
#include <fstream>
#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Indica un archivo de lecturas\n";
        return 2;
    }
    std::ifstream entrada(argv[1]);
    if (!entrada) {
        std::cerr << "No se pudo abrir el archivo\n";
        return 1;
    }
    unsigned total = 0;
    std::string linea;
    while (std::getline(entrada, linea)) {
        if (linea.empty()) continue;
        std::cout << linea << '\n';
        ++total;
    }
    if (entrada.bad() || !entrada.eof()) {
        std::cerr << "La lectura no terminó correctamente\n";
        return 3;
    }
    std::cout << "Lecturas: " << total << '\n';
}
```

Ejecuta:

```bash
g++ -std=c++17 -Wall -Wextra -Wpedantic main.cpp -o ejemplo && ./ejemplo lecturas.txt
```

Resultado esperado:

```text
El Caribe
Aprender C++
Lecturas: 2
```

## ¿Cuándo usarlo?

Para importar listas de texto de tu propio proyecto. Si necesitas campos o formatos con separadores, define esas reglas aparte.

## Ponlo en práctica

Prueba primero con `vacio.txt`, luego con `no-existe.txt`. Los nombres de archivo se pasan después de `./ejemplo`.

**Comprueba tu resultado:** Con el archivo vacío aparece `Lecturas: 0`. Con el inexistente aparece `No se pudo abrir el archivo` y el programa termina con código 1.

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).
