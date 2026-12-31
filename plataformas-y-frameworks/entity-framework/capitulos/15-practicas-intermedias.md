# 15 · Prácticas intermedias

[← Capítulo 14](14-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-practicas-avanzadas.md)

La oficina de préstamos tiene catálogos, ejemplares y movimientos. Ahora practica combinar relaciones, cambios y lecturas sin alterar ninguna base real: los ejercicios son independientes y permiten resolver en papel.

### Antes de continuar

**Requisitos:** 05–10; consulta relaciones, migraciones, seguimiento, transacciones y carga. Usa solo un contexto desechable si ya existe.

**Recupera sin mirar:** Qué diferencia hay entre una entidad sin hijos y una que aún no los ha cargado?

## Las piezas que vas a usar

- Una clave foránea identifica al padre por Id, no por nombre (05–06). Una migración modifica esquema; necesita copia y revisión antes de aplicar (07).
- Una consulta proyecta campos, el seguimiento permite registrar cambios (08). Una transacción agrupa operaciones y solo se confirma con Commit; un Rollback revierte lo no confirmado. Verifica en un nuevo contexto (09).
- Include carga relaciones de forma anticipada; una proyección puede solicitar solo campos necesarios. Mantén padres sin hijos si el requisito pide todos, no supongas que cero es ausencia de entidad (10).

## Del ejemplo a una hipótesis

**Predice primero:** Un padre tiene cero hijos y otro dos; si una unión devuelve solo filas con hijos, representa el informe de todos los padres?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

En un catálogo ficticio S1 tiene préstamo P4; S2 no tiene préstamos. Informe de todos: S1→1, S2→0. Una unión interna pierde S2; una proyección de recuentos por padre lo conserva. Si P4 se mueve a S2, cambia la clave foránea; solo tras guardar y comprobar en contexto nuevo puedes afirmar que se persistió. Si se cancela la transacción, se conserva el estado inicial. Estos datos son calentamiento independiente de los retos.

</details>

![Relaciona por clave → Predice transacción → Comprueba nueva lectura](../assets/mapa-15.svg)

### Cuándo usarlo

Antes de abordar pruebas de proveedores y mantenimiento; conserva trazas, no alteres datos originales.

### Prácticas independientes

Conserva predicción, decisión, datos y comprobación razonada; si tienes entorno autorizado, anota por separado versión, ejecución y salida. No uses producción ni mires soluciones antes de intentar.

#### 1 · Fácil — Relaciones sin pérdida

Padres: 8 Centro, 9 Centro, 10 Norte. Hijos: 41→8, 42→10, 43→8. Relaciona por Id, lista todos los padres y cantidad de hijos. Intento de agregar hijo 44→99 debe rechazarse.

**Aceptación:** Tres padres, sin fusionarlos, detectar referencia inexistente.

#### 2 · Intermedia — Cancelación de movimientos

Cuentas ficticias 21 saldo 8 y 22 saldo 3; transfiere 5 de 21 a 22. Se produce fallo justo después del primer SaveChanges, dentro de transacción sin Commit. Traza estado inicial, intermedio dentro de transacción y final tras rollback. Después plantea ejecución exitosa.

**Aceptación:** No confunde cambio intermedio con base confirmada; verifica ambos saldos desde nuevo contexto.

#### 3 · Difícil — Proyección y migración

Esquema ficticio Socio(Id,Nombre), Ejemplar(Id,SocioId), requiere añadir Etiqueta opcional en copia. Filas Socio 1 Ana,2 Ana,3 Sol; Ejemplar 9→2,10→2. Informe solo Id y total. Describe revisión y respaldo de migración; dos estrategias de consulta (una por padre y proyección), sin afirmar tiempos.

**Aceptación:** Preserva tres filas y ceros; diferencia esquema, viajes propuestos y evidencia; no tocar producción.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra entorno y repetición aparte.

- **24 h:** Padres 5 y 6 con nombre igual, hijos 21→6: recuentos.
- **7 días:** Saldos 4 y 9, traslado 2, fallo tras primera escritura dentro de transacción sin confirmar.
- **30 días:** Añadir columna opcional en copia; informe anterior tiene dos Id y devuelve uno tras cambiar consulta. ¿Comparas tiempos?

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-15).

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Verificación:** revisión documental y contraste de diseño; ejecución específica y aprendizaje observado pendientes.

Fuentes: [Transacciones EF6](https://learn.microsoft.com/en-us/ef/ef6/saving/transactions) · [Carga relacionada](https://learn.microsoft.com/en-us/ef/ef6/querying/related-data) · [Migraciones](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/migrations/).

[← Capítulo 14](14-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-practicas-avanzadas.md)
