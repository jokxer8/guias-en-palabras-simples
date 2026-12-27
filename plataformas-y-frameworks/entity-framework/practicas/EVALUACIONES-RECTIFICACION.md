# Rectificación de evaluaciones · Entity Framework 6 desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

<details><summary>Revisión del caso Inventario local de señales</summary>

Anotaciones de clave/mapeo y Fluent IsRequired/HasMaxLength(4); A123 válido, otros inválidos. Un registro recuperado desde contexto nuevo si ejecución y guardado correctos.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>

<a id="modulo-2"></a>

## Módulo 2

<details><summary>Revisión del caso Catálogo de cursos ficticio</summary>

Claves y FK coherentes; tabla unión para N:M. Up agrega columna opcional; Down puede perder datos, no ejecutar sin evidencia de recuperación. Proyección de escalares no registra entidades, consulta normal sí, AsNoTracking no equivale a permiso de lectura.

Comprueba que cada evidencia corresponde al entorno real; si el resultado no coincide, revisa primero datos y tipos, luego la regla aplicada, y repite.

</details>
