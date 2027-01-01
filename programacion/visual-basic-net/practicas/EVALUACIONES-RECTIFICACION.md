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

<a id="modulo-3"></a>

## Módulo 3

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-3) · [Refuerzo](../capitulos/09-genericos-y-linq.md).

<details>
<summary>Resultado y diagnóstico del módulo</summary>

Lista 3,5,3; una comparación >3 devuelve solo 5. ZIP y fuente devuelven LISTA, nombre interno registro.txt. Si cambia búsqueda a registros.txt no se encuentra: restaura y confirma ambas lecturas. Entrada 3→9, tres formato, 2147483648 rango, 1→3, 5→15, 6 y 0 rechazo; todos con mensaje Fin. Si se calcula fuera de Try o se convierte inválido en cero, desaparece el contraste; corrige rama. Caja devuelve 0,3,3 (3 filas), Libro 5 (1 fila), Nada 0 filas; conserva cuatro registros. Si se usa If Read, Caja pierde dos filas; While recorre todas. Si se filtra stock positivo, se pierde la fila de cero. Con parámetro el valor no altera SQL. Repite con Caja 0,2,2, Libro 4 y criterio >=2; conserva repetidos y orden.

</details>

<a id="recuperacion-3"></a>

### Recuperación del módulo 3

<details>
<summary>Rectificación de los repasos acumulativos</summary>

- 24 h: 2,2,3; 2 entero, x formato.
- 7 días: Ambas lecturas SOL; Sol 0 y 3, dos filas; Nada 0 filas.
- 30 días: If Read o filtro de stock puede perder coincidencia; consulta completa 0 y 2, Nada 0 filas, conserva 3.

</details>

<a id="modulo-4"></a>

## Módulo 4

[Volver al enunciado](EVALUACIONES-ACUMULATIVAS.md#modulo-4) · [Refuerzo](../capitulos/13-windows-forms-y-wpf.md).

<details>
<summary>Resultado y diagnóstico del módulo</summary>

Las cantidades dan False, True, True, True, False. Una regla cantidad=2 OrElse cantidad=6 pierde 4; corrige cantidad >= 2 AndAlso cantidad <= 6. El texto x no convierte mediante TryParse; muestra rechazo aunque antes hubiera éxito. Para 4, botón deshabilitado, progreso 0/4, 1/4, 2/4, 3/4, 4/4, Terminado, botón habilitado. Con fallo antes de informar el tercero, 0/4, 1/4, 2/4, Falló, botón habilitado. La espera Task.Delay con Await y Finalmente (Finally) separa espera, éxito y limpieza. Mover Terminado a Finally daría éxito falso; conservarlo tras For dentro de Try y habilitar solo en Finally. Reintento: rango 1–4, datos 0,1,3,4,5,"x" y fallo antes de informar el segundo avance de cantidad 3: comprueba ambas ramas. Otra implementación que preserve criterios y estado es válida. No declares ejecución de interfaz por trazarla.

</details>

<a id="recuperacion-4"></a>

### Recuperación del módulo 4

<details>
<summary>Resultados de los repasos</summary>

- 24 h: rechazo, acepta, acepta, acepta, rechazo, rechazo por formato.
- 7 días: 0/3, 1/3, Falló; habilitado, no Terminado.
- 30 días: rechaza 2, acepta 3,4,5, rechaza 6; para 5 avanza 0/5,1/5,2/5,3/5, Falló; habilita en Finally.

</details>

<a id="evaluacion-final"></a>

## Evaluación final

[Volver al encargo](EVALUACIONES-ACUMULATIVAS.md#evaluacion-final) · [Cierre](../capitulos/18-practicas-avanzadas.md)

<details>
<summary>Contrasta después del intento</summary>

A True/4, False/4, True/9, False/9; B True/3, False/3, True/5. Reporte A=9 B=5. Si File.Exists devuelve True, no escribas; compara FIJO. Repite: A True/3, True/5, False/5; B False/0, True/4. Si se suma antes de validar, el rechazo de 6 en A da 10; corrige la posición de asignación y vuelve a comprobar.

Recuperación: True/2, False/2, True/4.

7 días: A True/2, False/2, True/6; B True/6, False/6.

30 días: A True/4, False/4, True/7; B True/2, False/2. Validar antes de sumar; comprobar File.Exists, no tocar CONSERVAR.

</details>
