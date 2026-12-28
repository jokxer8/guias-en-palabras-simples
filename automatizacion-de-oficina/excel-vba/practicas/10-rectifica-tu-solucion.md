# 10 · Rectifica tu solución

[← Capítulo](../capitulos/10-funciones-propias-y-controles.md) · [Pistas](10-pistas.md)

Consulta después de tu intento. Resultados razonados, no ejecuciones en Excel de escritorio con VBA.

## Fácil

Function Tarifa(ByVal cantidad As Double) As Double: Tarifa = cantidad * 8: End Function (en líneas separadas). Sub usa MsgBox para cada valor: 0,24,800. Si asignas a otra variable en vez del nombre de la función, no retorna el cálculo. Reintento cantidad 1.5 → 12.

## Intermedia

VarType = vbBoolean → Cancelado; CDbl y <0 Or >25 → Fuera de rango; si no, Function multiplica por 20. Espera cancelado,0,30,500,fuera,fuera. Variante defectuosa respuesta=False rechaza cero; cambia a prueba de tipo. Reintento 0.5 →10.

## Difícil

Rechazar <2 Or >10; si no Costo = cantidad*4. 1 fuera,2→8,5→20,10→40,11 fuera,Cancelar distinto. Si el código usa <=2, detecta con 2 y conserva 5,10. Alternativa con If inclusivo y Else rechazo. Reintento intervalo 3–7, precio4: 2 fuera,3→12,5→20,7→28,8 fuera.

## Repasos individuales

- **24 h:** 0,12,15; devuelve número.
- **7 días:** Cancelado,0,18,36,fuera.
- **30 días:** Fuera,15,21,27,fuera,cancelado; comprobar <5 y >9, distinguir tipo antes convertir.

La corrección no acredita autonomía por sí sola; repite con los datos nuevos indicados y compara tu traza.
