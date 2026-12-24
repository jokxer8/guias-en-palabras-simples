# Rectifica tu solución · Capítulo 01

[← Capítulo](../capitulos/01-distingue-entidad-contexto-y-orm.md) · [Pistas](01-pistas.md)

| Id | Nombre |
|---:|---|
| 1 | Martillo |
| 2 | Martillo |

Cada fila se corresponde con una entidad diferente. Crear un objeto en memoria no crea una fila; el contexto tiene que confirmar el cambio con el motor. Una nueva sesión debe permitir recuperar los datos de la misma base, si se guardaron correctamente.
