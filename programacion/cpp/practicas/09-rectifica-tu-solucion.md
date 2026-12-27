# 09 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/09-separa-el-programa-en-archivos.md) · [Pistas](09-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Con 3 y 0 imprime Lecturas: 3 y Lecturas: 0; encabezado e implementación intactos.

**Si tu intento falla:** La función de conteo no cambia al cambiar títulos; modifica solo datos de main y verifica tamaño.

## Intermedia

return datos.size()==0; imprime resultado de bool o mensaje; 1 elemento false, vacío true.

**Si tu intento falla:** Si firma del encabezado no coincide con definición, enlace falla: copia firma exacta y devuelve size()==0.

## Difícil

Compilar solo main causa error de enlace; ambos .cpp con firma idéntica permiten contar 2 y 4. No confundir con error de sintaxis.

**Si tu intento falla:** Solo compilar main no resuelve la función definida aparte; agrega implementación al comando sin duplicar main.

**Un intento nuevo sin consultar:** Usa función conteo con cuatro títulos y vacío, conserva los dos .cpp. Conserva tu predicción y registra qué ocurrió.

Parte de [catalogo.hpp](../ejemplos/09/catalogo.hpp), [catalogo.cpp](../ejemplos/09/catalogo.cpp) y [main.cpp](../ejemplos/09/main.cpp); renombra la función de conteo a cuentaLecturas en las tres referencias, y crea dos colecciones {"A","B"} y {"A","B","C","D"}. Compila primero solo main.cpp para reconocer diagnóstico de enlace; conserva el código y añade catalogo.cpp a la orden, como `g++ -std=c++17 main.cpp catalogo.cpp -o ensayo`. Después de éxito, muestra dos resultados 2 y 4. Si aparece error de declaración, revisa firmas; si es referencia indefinida, revisa el archivo de implementación y el nombre exacto.
