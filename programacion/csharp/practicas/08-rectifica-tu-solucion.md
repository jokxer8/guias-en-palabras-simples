# Rectifica tu solución · 08

[Volver al capítulo](../capitulos/08-filtra-y-ordena-datos-con-linq.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Construye dos registros con el modelo del capítulo y consulta `var pendientes=lista.Where(t=>!t.Completada).ToList();`. B2 queda; lista.Count sigue 2. Si usaste RemoveAll, se perdió A1. Variante ambas hechas.

### Intermedio

Con Z(1),A(1),B(2),X(0 hecha) usa `Where(t => !t.Completada).OrderBy(t=>t.Prioridad).ThenBy(t=>t.Titulo,StringComparer.Ordinal).ToList()`. Sale A,Z,B. Omitir ThenBy deja Z antes de A: esta prueba detecta el desempate. Cambia solo B a prioridad 0 como variante.

### Difícil

Con un record que añade Id al modelo del ejemplo, la vista inicial de las fichas es P2,P1,P3 (A,Z,B); P4 se excluye. Después de prioridad 0 para P3: P3,P2,P1. El record del ejemplo puede reconstruirse en una nueva lista con los datos modificados conservando todos los IDs; no requiere aprender asignación de propiedades inmutables. Al marcar todos hechos, la vista queda vacía y el origen sigue de longitud cuatro. Si reutilizas pendientes anterior sin consultar de nuevo, verás un resultado obsoleto. Variante cambiar P1 a prioridad 3.

[Regresa al enunciado](../capitulos/08-filtra-y-ordena-datos-con-linq.md).
