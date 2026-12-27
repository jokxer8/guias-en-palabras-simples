# 10 · Lee archivos y trata los errores

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-separa-el-programa-en-archivos.md) · [Siguiente →](11-practicas-faciles-explica-y-modifica-un-programa.md)

## Prepara el terreno

**Antes de comenzar:** Capítulo 08, RAII, y 09 archivo de código. Prepara textos ficticios locales.

**Recupera sin mirar:** Recuerda diferencia entre archivo vacío y ausente. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `argv[1]` contiene primer argumento después del programa; `argc`!=2 evita usar una posición inexistente; unsigned es entero no negativo; `continue` salta el resto de vuelta; `empty` comprueba cadena; bad/eof distinguen fallos.

## Antes de seguir

`std::ifstream` abre un archivo para leerlo y `std::getline` intenta obtener la próxima línea. Un archivo abierto sin líneas no equivale a un archivo que nunca pudiste abrir. Usa lo aprendido de RAII: la clase se encarga de cerrar. Predice un resultado distinto para cada caso antes de mirar las instrucciones.

## ¿Por qué?

Un catálogo vacío y un archivo que no se pudo abrir no significan lo mismo.

## ¿Para qué?

Para distinguir qué leyó el programa y qué error debe avisar antes de presentar resultados.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Abre el archivo con `std::ifstream` y verifica la apertura. Lee línea a línea con `std::getline`; al salir, `bad()` o terminar sin llegar al fin indican un fallo de lectura. Las líneas vacías se omiten por decisión del ejemplo. RAII cierra el archivo al acabar.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![¿Se abrió el archivo? → Sí: lee líneas → Fin normal: muestra total → Fallo: avisa; no confirma el total](../assets/10-recorrido.svg)

</details>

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

<details>
<summary>Resultado del ejemplo guiado</summary>

Resultado esperado:

```text
El Caribe
Aprender C++
Lecturas: 2
```

</details>

## ¿Cuándo usarlo?

Para importar listas de texto de tu propio proyecto. Si necesitas campos o formatos con separadores, define esas reglas aparte.

## Modificación guiada

Prueba primero con `vacio.txt`, luego con `no-existe.txt`. Los nombres de archivo se pasan después de `./ejemplo`.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba tu resultado:** Con el archivo vacío aparece `Lecturas: 0`. Con el inexistente aparece `No se pudo abrir el archivo` y el programa termina con código 1.

</details>

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Lee dos títulos y una línea vacía.

**Entregable, restricciones y aceptación:** entrega salida y total. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Prueba archivo vacío y archivo inexistente, registra estado y salida de error..

**Entregable, restricciones y aceptación:** . Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Crea texto con una última línea sin salto final y otra vacía.

**Entregable, restricciones y aceptación:** prueba llamada sin argumento y con archivo; entrega estado y justificación de línea final. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una lectura muestra total parcial: contrasta apertura, líneas, fin y estado de retorno. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: rehace el reto fácil con datos distintos, sin mirar.
- En 7 días: combina la práctica intermedia con el concepto recuperado al inicio.
- En 30 días: resuelve un caso análogo al difícil, con otro contexto, y conserva la comparación.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).
