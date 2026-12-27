# 12 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md) · [Pistas](12-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

ID 3 mantiene 2, ID 7 queda 6; ID 9 se rechaza, no agrega registro.

**Si tu intento falla:** No agregues ID9 ausente: recházalo y deja dos registros.

## Intermedia

-1 rechazado sin cambios; 0 permitido y modifica solo 7.

**Si tu intento falla:** Una cantidad negativa se rechaza antes de asignar, cero sí se acepta; conserva cantidad previa a petición inválida.

## Difícil

Vista 3,5,7; original 5,7,3. Si omites desempate, un orden estable por cantidad deja 5 antes de 3 y no cumple. Si todos pasan a 4, vista 3,5,7 y original intacto.

Para verificar la segunda clave usa este archivo local C++17:

~~~cpp
#include <algorithm>
#include <iostream>
#include <vector>

struct Registro {
    int id;
    int cantidad;
};

bool antes(const Registro& a, const Registro& b) {
    if (a.cantidad != b.cantidad) return a.cantidad > b.cantidad;
    return a.id < b.id;
}

void mostrar(const std::vector<Registro>& datos) {
    for (const Registro& item : datos) {
        std::cout << item.id << ' ';
    }
    std::cout << '\n';
}

int main() {
    std::vector<Registro> original{{5,4},{7,2},{3,4}};
    auto vista = original;
    std::stable_sort(vista.begin(), vista.end(), antes);
    mostrar(vista);
    mostrar(original);
}
~~~

`stable_sort` es una herramienta auxiliar de la biblioteca: igual que sort, ordena; conserva el orden original entre elementos que el comparador considera equivalentes. Con las dos claves, el resultado esperado no depende de ese detalle. Para comprobar una solución incompleta quita el desempate (en la copia de prueba retorna false cuando la cantidad es igual): saldrá 5 antes de 3, detectando el criterio omitido. El código de solución debe conservar ambas claves y el vector original.

**Si tu intento falla:** Si ordenas solo por cantidad, dos fichas empatadas quedan en orden de entrada; prueba empate 3 y 5 y usa segunda clave.

## Rectificación del ejercicio anterior (archivo conservado)

# 12 · Rectifica tu solución

[Volver al capítulo](../capitulos/12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md)

## P3 · Actualiza por ID

Revisa que la cantidad no sea negativa; si el iterador coincide con `end()` devuelve `false`. Si existe, asigna `it->cantidad = nueva` y devuelve `true`. Tras los rechazos queda [(30,4),(10,5),(20,1)].

## P4 · Genera un resumen reproducible

`if (a.cantidad != b.cantidad) return a.cantidad > b.cantidad; return a.id < b.id;`. La copia queda [(10,5),(20,5),(30,4)] y el orden original de IDs sigue [30,10,20]. Con vector vacío, la copia también queda vacía.

**Un intento nuevo sin consultar:** Con IDs 1 y 5, cantidades 1 y 2, cambia ID5 a 9 y prueba 8 ausente. Conserva tu predicción y registra qué ocurrió.
