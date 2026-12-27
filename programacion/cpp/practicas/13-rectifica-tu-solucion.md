# 13 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/13-practicas-dificiles-construye-un-catalogo-de-lecturas.md) · [Pistas](13-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

11 Sol,12 Mar. Dos títulos iguales eran válidos antes del cambio.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Intermedia

Primer lote rechazado sin candidato; segundo aceptado si resto válido.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Difícil

ID ausente no produce candidato; existente modifica exactamente una fila; original intacto. No asegures recuperación ante corte físico.

Si tu respuesta es distinta, compara primero los datos y después la decisión. Una alternativa que cumple todos los casos y restricciones es válida.

## Rectificación del ejercicio anterior (archivo conservado)

# Rectifica tu solución · Dos libros con el mismo título

[Volver al enunciado](../capitulos/13-practicas-dificiles-construye-un-catalogo-de-lecturas.md) · [Volver a las pistas](./13-pistas.md)

Con 7 y 8 llamados Río, cambia solo 8 a Río revisado. Buscar 99 devuelve ausente y no crea un registro nuevo.

Compila con G++ en modo C++17. Usa una carpeta de práctica propia.

```cpp
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <sstream>
#include <stdexcept>
#include <string>

using Catalogo = std::map<int, std::string>;

Catalogo cargar(std::istream& entrada) {
    Catalogo c;
    std::string linea;
    while (std::getline(entrada, linea)) {
        std::istringstream fila(linea);
        int id;
        std::string titulo;
        if (!(fila >> id) || id <= 0 || fila.get() != '\t'
            || !std::getline(fila, titulo) || titulo.empty()
            || !c.emplace(id, titulo).second)
            throw std::runtime_error("Registro inválido o repetido");
    }
    if (entrada.bad() || !entrada.eof())
        throw std::runtime_error("Error al leer el catálogo");
    return c;
}

bool cambiar(Catalogo& c, int id, const std::string& titulo) {
    auto it = c.find(id);
    if (it == c.end() || titulo.empty() || titulo.find('\n') != std::string::npos)
        return false;
    it->second = titulo;
    return true;
}

void guardar(std::ostream& salida, const Catalogo& c) {
    for (const auto& [id, titulo] : c) salida << id << '\t' << titulo << '\n';
    if (!salida) throw std::runtime_error("Error al escribir el catálogo");
}

int main() {
    std::istringstream entrada("7\tRío\n8\tRío\n");
    auto c = cargar(entrada);
    assert(cambiar(c, 8, "Río revisado"));
    assert(!cambiar(c, 99, "No existe") && c.at(7) == "Río" && c.size() == 2);
    std::ostringstream copia;
    guardar(copia, c);
    std::istringstream recarga(copia.str()), vacio("");
    assert(cargar(recarga) == c && cargar(vacio).empty());
    for (const auto* invalido : {"8\tRío\n8\tOtro\n", "texto\n"}) {
        std::istringstream datos(invalido);
        bool fallo = false;
        try { (void)cargar(datos); } catch (const std::runtime_error&) { fallo = true; }
        assert(fallo);
    }
    std::ofstream archivo("catalogo-candidato.tsv");
    if (!archivo) return 1;
    guardar(archivo, c);
    archivo.close();
    if (!archivo) return 2;
    std::ifstream lectura("catalogo-candidato.tsv");
    if (!lectura || cargar(lectura) != c) return 3;
    std::cout << "Catálogo comprobado por ID.\n";
}
```

El candidato se escribe en una carpeta de prueba, nunca en el original. El orden de salida es por ID, no por llegada. En un proyecto real, abre explícitamente tu archivo fuente y comprueba ese resultado antes de llamar a cargar.
