# 06 · Resume pedidos sin ocultar clientes

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda cómo una clave identifica al cliente. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. LEFT JOIN conserva el cliente sin pedidos; COUNT(p.id) omite coincidencias ausentes; COALESCE toma el primer valor no nulo.

**Predice antes de ejecutar:** Qué debe aparecer para Ana, que no hizo pedidos? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Un resumen que incluye quien no compró

Ana aparece en la lista de clientes, pero no tiene pedidos. El informe debe mostrarla con cero, no hacerla desaparecer. Después compararás este cruce de tablas con apilar dos listados de turnos.

## ¿Por qué?

Si una persona todavía no ha comprado, un informe comercial puede necesitar mostrarla con cero.

## ¿Para qué?

Cruza por el ID del cliente, reúne pedidos por cliente y calcula cantidad y total. `UNION ALL` permite apilar dos listados compatibles sin borrar repeticiones.

## ¿Cómo?

![Clientes y pedidos → Agrupa por ID → Lee cantidad y total](../assets/06-recorrido.svg)

**Antes de ejecutar:** `LEFT JOIN` conserva a cada cliente. `GROUP BY` junta sus filas por identidad; `COUNT(p.id)` cuenta pedidos reales y `SUM(p.monto)` suma importes conocidos. `COALESCE` da un valor alterno cuando la suma es `NULL`. Calcula el total de Marta y predice qué verá Ana en las columnas de cantidad y total.

En MySQL 8.4, usa la base desechable de tu sesión de práctica. No agrupes solo por nombre: dos clientes pueden llamarse igual.

```sql
CREATE TEMPORARY TABLE clientes06(id INT PRIMARY KEY, nombre VARCHAR(30));
CREATE TEMPORARY TABLE pedidos06(id INT PRIMARY KEY, cliente_id INT, monto DECIMAL(8,2));
INSERT INTO clientes06 VALUES (1,'Marta'),(2,'Luis'),(3,'Ana');
INSERT INTO pedidos06 VALUES (10,1,25.00),(11,1,15.00),(12,2,12.00);

SELECT c.nombre, COUNT(p.id) AS pedidos, COALESCE(SUM(p.monto),0) AS total
FROM clientes06 AS c LEFT JOIN pedidos06 AS p ON p.cliente_id=c.id
GROUP BY c.id,c.nombre ORDER BY c.id;

SELECT 'mañana' AS turno, 2 AS pedidos
UNION ALL SELECT 'tarde', 1
ORDER BY turno;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Marta/2/40.00, Luis/1/12.00 y Ana/0/0.00. La segunda consulta da dos filas: mañana/2 y tarde/1.

</details>

## ¿Cuándo usarlo?

Usa JOIN para sumar columnas al mismo informe; UNION ALL para apilar filas. Agrega antes del cruce si unir otro detalle multiplicaría cada pedido.

## Ensayo guiado

Muestra únicamente clientes con al menos dos pedidos.

### Investiga y modifica

Cambia solo LEFT JOIN por INNER JOIN y explica a quién perdiste. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa clientes/pedidos y agrega a Noa id4 y pedido 13/2/10.00.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Cuenta pedidos por cliente, incluidos ceros. |
| Intermedia | Calcula importe por cliente y conserva solo quienes tengan dos o más pedidos. |
| Difícil | Reconcilia el total de clientes con los que no pidieron; demuestra que COUNT(*) no sirve para contar pedidos reales en LEFT JOIN. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Clientes 1 Luz,2 Ana,3 Eva; pedidos 10/1/8,11/1/3,12/2/2: cuenta por cliente.
- **7 días:** Filtra dos pedidos o más y suma importe.
- **30 días:** El informe dice que Eva tiene 1 pedido; identifica contador incorrecto y coteja tres pedidos y suma 13.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en MySQL 8.4 pendiente.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 14–18, 53 y 60.

[← Anterior](05-cambia-filas-y-verifica.md)

**Siguiente, después de practicar:** [Capítulo 07](07-limpia-texto-y-convierte-una-hora.md).
