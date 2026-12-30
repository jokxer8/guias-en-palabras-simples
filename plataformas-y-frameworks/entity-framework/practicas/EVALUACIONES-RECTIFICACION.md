# Rectificación de evaluaciones · Entity Framework 6 desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. El primer apartado responde al caso original; las secciones de comprobaciones discriminantes responden a las ampliaciones 3.1. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

<details><summary>Revisión del caso Inventario local de señales</summary>

Anotaciones de clave/mapeo y Fluent IsRequired/HasMaxLength(4); A123 válido, otros inválidos. Las filas válidas se recuperan desde contexto nuevo si ejecución y guardado correctos.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>

<a id="modulo-2"></a>

## Módulo 2

<details><summary>Revisión del caso Catálogo de cursos ficticio</summary>

Claves y FK coherentes; tabla unión para N:M. Up agrega columna opcional; Down puede perder datos, no ejecutar sin evidencia de recuperación. Proyección de escalares no registra entidades, consulta normal sí, AsNoTracking no equivale a permiso de lectura.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>


## Comprobaciones discriminantes y recuperación 3.1

<details>
<summary>Módulo 1 · Comprueba la competencia concreta</summary>

A123,ABCD,A válidos; ABCDE y null inválidos. Deben recuperarse tres filas con claves distintas y columnas previstas. Detecta IsRequired ausente con null, máximo ausente con ABCDE, mínimo 4 erróneo con A. No guardes los inválidos.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1).

</details>

<a id="recuperacion-1"></a>

<details>
<summary>Módulo 1 · Rectificación de recuperación</summary>

24 h: AB válido, null y ABCD inválidos; consultar otro contexto del mismo catálogo confirma persistencia.

7 días: A y ABC válidas; ABCD/null inválidas; dos filas. 30 días: MAPA y M válidas; otras dos inválidas; demuestra validación y nueva consulta, no inferir del objeto.

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-1).

</details>

<details>
<summary>Módulo 2 · Comprueba la competencia concreta</summary>

A tiene dos, B cero; una ficha; cursos C1=1,C2=2, dos participantes y tres vínculos. FK99 no se agrega. Up agrega nullable, Down pierde datos de columna; respaldo recuperable. Proyección escalar no sigue entidades, consulta normal 2, AsNoTracking 0; no se prueban permisos. Si se pierden salas vacías o duplica P1, falla.

[Regresa al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2).

</details>

<a id="recuperacion-2"></a>

<details>
<summary>Módulo 2 · Rectificación de recuperación</summary>

24 h: Clave apunta al padre; ausencia de hijos válida; proyección escalar no rastrea entidad, consulta normal sí en contexto limpio.

7 días: X=1,Y=0, una ficha, dos vínculos de un participante; huérfano no entra; proyección 0 vs normal 1 seguimiento. 30 días: no aplicar DropColumn inesperado; requiere copia restaurable, Up adición y recuento 2.

[Regresa a las actividades](EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

</details>

<a id="modulo-3"></a>

## Módulo 3 · Cambios, relaciones y rendimiento

<details>
<summary>Solución, criterio y rectificación</summary>

1. Tras el fallo se revierte la transacción; el préstamo no queda confirmado y el stock conserva su valor anterior. Verifica con contexto nuevo; no uses el estado aún seguido como prueba de persistencia.
2. A:2, B:0, C:1. Una unión que elimina B incumple la regla.
3. A(Id1) y C(Id3) comparten Norte; la ubicación es valor, las claves siguen siendo diferentes.
4. Z es candidato documental porque explicita familia, destino y ambas funciones. A X le falta evidencia de transacciones; Y es otra familia. Ninguno se considera ejecutado.
5. Mínimo 3: P2 y P3; con >3 solo P3. Mínimo 6: vacío. A=4 comandos, B=1 según las trazas, sin inferir velocidad ni SQL real. Una prueba en memoria verifica regla y mutación, otra en EF6 con proveedor real registra versión, parámetros ficticios, identidades obtenidas y comandos; no sustituir integración por modelo.

Si falló la transacción, repasa 09; si omitiste un padre, 10; si fusionaste identidades, 11; si confundiste familias, 12; si omitiste frontera o medición, 13. Repite tras 24 h con claves distintas, stock 2, 6, 8 y mínimo 6. Registra autonomía por separado.

</details>

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

- **24 h:** X:1, Y:0; conservar ambos. Un comando frente a tres solo es comparación válida con resultados iguales y condiciones comparables.
- **7 días:** >=4 incluye 4 y 9; >4 solo 9. Registrar proveedor EF6, versión y destino, resultados reales, datos de prueba y registro de comandos.
- **30 días:** Revertir; verificar devolución ausente y stock inicial con contexto nuevo. Mantener claves de ambas salas aunque ubicación coincida, preservar padre con cero recursos.
