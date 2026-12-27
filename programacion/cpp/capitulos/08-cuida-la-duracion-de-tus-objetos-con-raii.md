# 08 · Cuida la duración de tus objetos con RAII

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-modela-una-ficha-con-struct-y-class.md)

Vas a guardar una nota de práctica. Quieres que el archivo se cierre incluso si decides salir antes de la función.

## Prepara el terreno

**Antes de comenzar:** Capítulos 04,07 y archivos en carpeta desechable; nunca archivos personales.

**Recupera sin mirar:** Recupera alcance de objeto local y retorno temprano. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** ofstream abre salida; ifstream abre entrada; !flujo consulta estado; flush solicita vaciado del búfer; `static_cast<`bool`>` interpreta estado; `argc` cuenta argumentos incl. programa; `char*[]` representa su lista no utilizada; getline lee línea; `eof/bad` señalan estado.

## Antes de seguir

RAII liga el cuidado de un recurso a la vida de un objeto. Al salir de la función, el objeto local `std::ofstream` se destruye y cierra el archivo; ese cierre también ocurre si hay un `return` temprano. Separa ese hecho de otro: cerrar un archivo no significa que se haya escrito una nota en él. Predice qué encontrará la lectura cuando no escribas.

## ¿Por qué?

Es fácil olvidar el cierre de un archivo cuando hay varias salidas. El objeto que administra el archivo puede encargarse de liberarlo.

## ¿Para qué?

RAII vincula un recurso con la vida de un objeto. std::ofstream gestiona un archivo abierto y lo cierra cuando se destruye.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

El flujo de salida pertenece a guardar. Si la función retorna antes, el objeto local se destruye igualmente. Usa una carpeta de práctica vacía: el ejemplo sobrescribe nota-raii.txt si ya existe. Se comprueba también la escritura mediante flush; esto no es una garantía de persistencia física ni verifica posibles errores del cierre implícito.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Abre el archivo → Escribe o retorna → Se destruye → se cierra](../assets/08-recorrido.svg)

</details>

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

## Modificación guiada

En una carpeta de prueba, guarda como nota.cpp y compila con `g++ -std=c++17 -Wall -Wextra -pedantic nota.cpp -o nota`. Ejecuta `./nota` y después `./nota sin-texto`. El argumento solo activa la salida anticipada.

<details>
<summary>Comprueba tu resultado</summary>

Sin argumento: «Leído: Prueba RAII». Con argumento: «Archivo vacío». El archivo se crea o se vacía al abrirse y se cierra incluso en ese retorno temprano.

</details>

## Un paso más

En un sistema real que necesita saber si el cierre falló, haz close explícito y comprueba el estado; el destructor sigue siendo un respaldo para otros caminos.

**Fuente de consulta:** [C++ Core Guidelines: gestión automática de recursos](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Escribe "Ficha" a un nuevo archivo de ensayo y reabre al retornar de función.

**Entregable, restricciones y aceptación:** entrega lectura. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Ejecuta dos copias del ejemplo, una con escribir=true y otra false en carpetas separadas.

**Entregable, restricciones y aceptación:** entrega tabla existencia/contenido. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Prueba apertura a ruta de directorio existente y a archivo permitido, sin tocar otro archivo.

**Entregable, restricciones y aceptación:** registra mensajes y estado. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si una salida está vacía, identifica si se abrió, escribió o retornó antes; conserva archivo de prueba. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Guarda «Ensayo» en archivo nuevo y reabre después de salir de la función.
- En 7 días: Prueba escribir=true y false en carpetas separadas; registra existencia y contenido.
- En 30 días: Una ruta es un directorio llamado «resultado», otra es un archivo nuevo; observa si puede abrirse para escribir, no toques otros archivos.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 09](09-separa-el-programa-en-archivos.md) después de intentar las prácticas.
