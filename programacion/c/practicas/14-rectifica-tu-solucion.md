# 14 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md) · [Pistas](14-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Original 5,2; temporal 3,3. No escribir original.

**Si tu intento falla:** Si aplicas directo al original, pierdes el punto de retorno: trabaja en una copia y compara origen 5,2.

## Intermedia

Primer movimiento temporal posible, segundo inválido; resultado rechazado, original 4,2 intacto y sin candidato.

**Si tu intento falla:** El segundo movimiento deja stock por debajo de cero aunque el primero sea válido; rechaza lote completo y no publica candidato parcial.

## Difícil

Candidato 6,5 solo si no existe; con TEST la creación falla y conserva contenido. Comprueba original 8,3 y registra estado; no hay garantía de corte eléctrico.

**Si tu intento falla:** La copia en memoria correcta no garantiza escritura; si wx detecta TEST, falla sin truncarlo. Comprueba después ambos archivos.

## Rectificación del ejercicio anterior (archivo conservado)

# Rectifica tu solución · Movimientos de inventario

[Volver al enunciado](../capitulos/14-practicas-dificiles-construye-y-comprueba-un-inventario.md) · [Volver a las pistas](./14-pistas.md)

Se parte de {7, 4}. Mover -3 en el primer producto y +2 en el segundo produce {4, 6}; mover -8 debe rechazar el lote entero.

Compila con GCC en modo C17. Usa una carpeta de práctica propia.

```c
#include <assert.h>
#include <stdio.h>
#include <string.h>

typedef struct { int id, cambio; } Movimiento;

static int aplicar(const int original[2], const Movimiento *m, int n,
                   int salida[2]) {
    int candidato[2];
    memcpy(candidato, original, sizeof candidato);
    for (int i = 0; i < n; i++) {
        int id = m[i].id, cambio = m[i].cambio;
        if (id < 0 || id >= 2 || cambio < -1000 || cambio > 1000) return 0;
        int nuevo = candidato[id] + cambio; /* ambas magnitudes acotadas */
        if (nuevo < 0 || nuevo > 1000) return 0;
        candidato[id] = nuevo;
    }
    memcpy(salida, candidato, sizeof candidato);
    return 1;
}

int main(void) {
    const int original[] = {7, 4};
    int salida[] = {-1, -1};
    const Movimiento mal[] = {{0, -1}, {0, -8}};
    const Movimiento bien[] = {{0, -3}, {1, 2}};
    assert(!aplicar(original, mal, 2, salida));
    assert(salida[0] == -1 && salida[1] == -1);
    const Movimiento fuera[] = {{2, 1}};
    assert(!aplicar(original, fuera, 1, salida));
    assert(aplicar(original, bien, 2, salida));
    assert(original[0] == 7 && original[1] == 4);
    FILE *f = fopen("inventario-candidato.txt", "wx");
    if (!f) return 1;
    int escrito = fprintf(f, "%d %d\n", salida[0], salida[1]);
    int cerrado = fclose(f);
    if (escrito < 0 || cerrado != 0) return 2;
    f = fopen("inventario-candidato.txt", "r");
    if (!f) return 3;
    int a, b;
    int leidos = fscanf(f, "%d %d", &a, &b);
    if (fclose(f) != 0 || leidos != 2 || a != 4 || b != 6) return 4;
    puts("Candidato comprobado; original intacto.");
}
```

Ejecuta en una carpeta desechable. El modo wx exige que el candidato no exista. No se instala como inventario definitivo ni se garantiza durabilidad ante un corte. Si una escritura falla, descarta el candidato incompleto después de inspeccionarlo.

**Un intento nuevo sin consultar:** Con original [6,2] simula -1 al primero y +2 al segundo, verifica que origen no cambia. Conserva tu predicción y registra qué ocurrió.
