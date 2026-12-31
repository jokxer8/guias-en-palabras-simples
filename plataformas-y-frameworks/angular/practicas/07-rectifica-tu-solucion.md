# 07 · Rectifica tu solución

[Capítulo](../capitulos/07-pipes-filtros-y-ordenamiento.md) · [Pistas](07-pistas.md)

## Fácil · Huerto

Conserva función vista del capítulo y usa estos datos en lugar de talleres. En plantilla, {{ t.nombre | uppercase }} presenta texto. Límite 1: 6 MENTA, 8 TOMILLO; 4: aviso. Fuente 6,4,8 y minúsculas. Con > el primer caso pierde Menta; recupera >= y verifica límite 3. Otra pipe no satisface mayúsculas salvo que el resultado sea igual sin escribir fuente.

## Intermedia · Biblioteca

La función del capítulo ordena por diferencia numérica y, si da cero, por ID. Límite 0: 5,1,9,13; límite 2: 1,9,13; límite 11: vacío. Track por id y no nombre, que se repite. Comparador sin desempate deja 9 antes de 1; resta por ID y comprueba ambos órdenes. Fuente 13,9,1,5 siempre. Reintento: invierte los dos mapas en la entrada, el resultado sigue igual. Una copia explícita antes de sort también es válida.

## Difícil · Horario

```typescript
return lista.filter(t => t.cupos >= minimo)
  .sort((a,b) => a.cupos - b.cupos || a.id - b.id);
```

Desde 2 quedan 3,5,6; desde 10 queda 6. Fuente 6,5,3 ambas veces. En el original sort altera la fuente, > excluye límite y falta desempate. Cada defecto se distingue con dato específico: 0 no excluye cupos positivos; usa 2 y 10, empate invertido y orden de llegada. Una copia superficial ordenada antes del filtro también vale si no se cambian objetos. Reintenta con (8,'c',4),(2,'a',1),(1,'b',1) y límites 1,4. Verifica fuente y posición final.
