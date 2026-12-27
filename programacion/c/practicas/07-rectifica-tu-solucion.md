# 07 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/07-lee-y-valida-texto-con-fgets.md) · [Pistas](07-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

A y ABCDEFG se aceptan; ABCDEFGH y línea vacía se rechazan. Conserva cero en éxito y distinto de cero en fallo.

**Si tu intento falla:** El terminador ocupa sitio: ocho letras no caben en char[8]; una lectura parcial no es aceptación del texto inicial.

## Intermedia

Cambia solo capacidad a 6 en copia. Cinco caracteres caben y seis se rechazan; sizeof adapta fgets automáticamente.

**Si tu intento falla:** Cambia la declaración y no codifiques el 8 en fgets; sizeof permite que la copia lea un máximo de cinco bytes útiles.

## Difícil

Siete + salto: getchar recibe salto; siete sin salto: EOF; ocho: recibe octavo y descarta resto. Primeros dos válidos, último no.

**Si tu intento falla:** Cuando falta el salto inicial no rechaces automáticamente: lee el siguiente byte; EOF normal o salto aceptan siete, octavo byte prueba exceso.

**Un intento nuevo sin consultar:** Con búfer de cinco posiciones prueba «ABCD», «ABCDE» y vacío. Conserva tu predicción y registra qué ocurrió.

Usa sin modificar el [programa completo de lectura](../capitulos/07-lee-y-valida-texto-con-fgets.md). Después de la primera lectura del búfer de ocho posiciones, los siete primeros bytes son ABCDEFG; el caso con salto tiene todavía salto pendiente, el caso sin salto termina normalmente y el de ocho caracteres tiene H pendiente. Una tabla de comprobación útil:

| Entrada | Primera lectura | Siguiente lectura | Acción |
|---|---|---|---|
| ABCDEFG + salto | ABCDEFG | salto | acepta |
| ABCDEFG sin salto | ABCDEFG | EOF normal | acepta |
| ABCDEFGH sin salto | ABCDEFG | H | rechaza y descarta resto |

No supongas que toda ausencia de salto es texto largo: distingue la siguiente lectura. El caso de ocho debe devolver estado diferente de cero, no imprimir ABCDEFG como si fuera válido.
