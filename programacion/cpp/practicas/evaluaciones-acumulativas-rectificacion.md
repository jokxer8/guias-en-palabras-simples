# C++ · Rectifica las evaluaciones acumulativas

[Enunciados](../EVALUACIONES-ACUMULATIVAS.md)

Compara después de intentar. Son soluciones razonadas, no evidencias de ejecución de estas evaluaciones nuevas.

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

<a id="modulo-3"></a>

## 08–10

[Volver al enunciado](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Revisar capítulo 10](../capitulos/10-lee-archivos-y-trata-errores.md).

Declara en .hpp la función que recibe la ruta y obtiene el resultado o estado; define en .cpp la apertura de ifstream y el recorrido. Devuelve un estado distinto cuando apertura o lectura fallan. Main llama a la función y comunica resultado. El archivo de tres líneas contiene dos títulos no vacíos; la última línea cuenta aunque no tenga salto final. Archivo vacío es éxito con 0; archivo ausente es error. Verifica `entrada.bad()` y `entrada.eof()` después del bucle. Compila ambas fuentes con g++ -std=c++17 y revisa el primer error; no cambies la forma de la función al reparar el enlace.

Para la nota, usa ofstream en una ruta de prueba elegida y verifica su estado, escribe, usa flush y verifica de nuevo. Al salir del alcance se cierra; esto no demuestra durabilidad física. Si falla apertura (p. ej., un directorio), no informes guardado correcto. Contar todas las líneas daría tres, no dos; devolver 0 en error de apertura ocultaría archivo ausente. Registra la diferencia entre el estado de lectura y el de escritura.
