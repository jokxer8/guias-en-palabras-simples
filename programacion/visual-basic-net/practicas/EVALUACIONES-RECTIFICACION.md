# Rectificación de evaluaciones · Visual Basic .NET desde cero

[← Evaluaciones](EVALUACIONES-ACUMULATIVAS.md)

No consultes antes de resolver. Estos resultados son predicciones editoriales, no ejecución nueva.

<a id="modulo-1"></a>

## Módulo 1

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Revisar capítulo 04](../capitulos/04-decisiones-y-cortocircuito.md).

<details><summary>Revisión del caso Preparación de cajas</summary>

4 paquetes y 3 unidades, promedio 12.5; (0,4) produce 0 completos y 0 resto; (19,0) y (-1,4) se rechazan; (20,4) produce cinco y cero. Una división decimal daría 4.75 para paquetes completos; omitir validación intentaría dividir entre cero. Diferencia tipos y protege con AndAlso/OrElse antes de `\` y Mod.

Para repetir, divide 22 entre 5 y calcula promedio con 7; compara también capacidad cero. Registra evidencia observada o deja ejecución pendiente.

</details>

<a id="modulo-2"></a>

## Módulo 2

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Revisar capítulo 08](../capitulos/08-clases-y-encapsulacion.md).

<details><summary>Revisión del caso Preparación de turnos</summary>

Siguiente día 16 marzo; lista 2 y luego 3; total cupos 3, B existente con 0 y C ausente. ByRef deja 2 en 1 y cero en cero; ByVal deja original 2. Primera sala: true/3, false/3, false/3, true/4; segunda true/1. Si omites control de exceso llegaría a 5; si mutas antes de validar, el rechazo no conservará 3; una variable común a ambas instancias cambiaría la primera al agregar en segunda.

Para repetir, lista Raúl y Leo, diccionario D=0 E=5, consulta D y F; para Sala capacidad 4, solicita 4 y 1 en primera y 2 en segunda. Registra evidencia observada o deja ejecución pendiente.

</details>
