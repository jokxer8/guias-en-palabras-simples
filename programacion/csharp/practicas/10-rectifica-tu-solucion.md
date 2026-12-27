# Rectifica tu solución · 10

[Volver al capítulo](../capitulos/10-prueba-reglas-del-programa.md)


## Tres retos · rectificación

Consulta después de intentar. Los resultados que siguen son expectativas razonadas; la ejecución de estas variantes en .NET queda pendiente.

### Fácil

Aplica el método del ejemplo a vacío, '  Sol  ' y 20 letras. Tras Trim: longitud 0 (rechazo),3 (admitido),20 (admitido). Si Sol se rechaza por espacios, verifica que comparaste el tamaño tras Trim. Variante solo espacios.

### Intermedio

Usa cadenas literales de 19,20 y 21 caracteres como casos, añade espacios a cada lado. Expectativas true,true,false. Compara cada una con el resultado del mismo método. Si 20 falla, revisa <= frente a <. Variante 18 y 22.

### Difícil

Crea una copia del verificador con máximo 4; casos aaa, aaaa, aaaaa con true,true,false. Muta <=4 por <4: aaaa falla, los demás aún pasan. Restaura <=4 y repite. Si mutas expectativa y regla a la vez, puedes ocultar el fallo; conserva la tabla antes de cambiar. Variante límite 6 y tamaños 5,6,7.

[Regresa al enunciado](../capitulos/10-prueba-reglas-del-programa.md).
