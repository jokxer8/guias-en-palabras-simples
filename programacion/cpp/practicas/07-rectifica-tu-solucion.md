# 07 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/07-modela-una-ficha-con-struct-y-class.md) · [Pistas](07-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

struct Ficha{std::string nombre; int cantidad;}; dos objetos conservan datos propios, p. ej. 2 y 5.

**Si tu intento falla:** El nombre repetido es válido, cada struct conserva su propio campo cantidad.

## Intermedia

true,true,false. Mantiene cero, no baja a negativo.

**Si tu intento falla:** Valida disponibilidad antes de decrementar: la tercera petición no modifica cero.

## Difícil

Reservar pasa, falla, liberar pasa, reservar pasa. Reserva disminuye y liberar aumenta solo si estaba ocupada; contador queda 0 o 1.

**Si tu intento falla:** Liberar cuando ya está libre no debe elevar disponibilidad por encima de 1: añade control y prueba la secuencia.

**Un intento nuevo sin consultar:** Crea dos «Tiza» con cantidades 2 y 4; muestra campos. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <iostream>
class Plaza {
    int disponible = 1;
public:
    bool reservar() {
        if (disponible == 0) return false;
        --disponible;
        return true;
    }
    bool liberar() {
        if (disponible == 1) return false;
        ++disponible;
        return true;
    }
};
int main() {
    Plaza p;
    std::cout << p.reservar() << '\n';
    std::cout << p.reservar() << '\n';
    std::cout << p.liberar() << '\n';
    std::cout << p.reservar() << '\n';
}
~~~
1,0,1,1 (cout muestra bool como 1/0 por defecto). Disponibilidad 1→0→0→1→0; liberar cuando ya libre devuelve false. Cada validación precede al cambio.
