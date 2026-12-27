# 10 · Lee archivos y trata los errores

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-separa-el-programa-en-archivos.md)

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

**Situación y objetivo:** Lee un archivo con "Mar", línea vacía y "Costa".

**Entregable, restricciones y aceptación:** entrega salida y total. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Prueba archivo vacío y archivo inexistente, registra estado y salida de error.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

### Difícil

**Situación y objetivo:** Crea texto con "Norte", una línea vacía y "Sur" sin salto final.

**Entregable, restricciones y aceptación:** prueba llamada sin argumento y con archivo; entrega estado y justificación de línea final. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una lectura muestra total parcial: contrasta apertura, líneas, fin y estado de retorno. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Lee «Luna», línea vacía, «Mar»; entrega dos títulos.
- En 7 días: Compara archivo de cero bytes con ruta inexistente en carpeta de prueba; registra salida y código.
- En 30 días: Crea «Sol» y «Viento» sin salto final en segunda línea, prueba también llamada sin ruta y explica diferencia.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Cierra por alcance y comprueba estado de flujo; Detecta error de enlace y recupera fuentes separadas; Distingue línea vacía, ausente y última línea.

[Evaluación del módulo 3](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](08-cuida-la-duracion-de-tus-objetos-con-raii.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-3). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 11](11-practicas-faciles-explica-y-modifica-un-programa.md) después de intentar las prácticas.

[Comprobaciones técnicas 3.1 de este alcance](../VALIDACION-3.1.md). Consulta el caso exacto ejecutado y sus límites.
