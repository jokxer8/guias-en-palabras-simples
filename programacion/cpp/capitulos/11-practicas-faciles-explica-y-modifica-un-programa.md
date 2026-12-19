# 11 · Prácticas fáciles: explica y modifica un programa

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](10-lee-archivos-y-trata-errores.md) · [Siguiente →](12-practicas-intermedias-resuelve-busquedas-y-cambios-de-datos.md)

![Modelo → vector → consulta → salida](../assets/11-recorrido.svg)

## Antes de seguir

Recupera dos escenas anteriores: recorrer un vector y leer un archivo línea a línea. Primero prueba el caso mínimo de cada una sin cambiar la regla. Luego escribe una entrada de frontera, como una cantidad igual al umbral, y otra que no puedas leer. Explica qué diferencia quieres ver en la salida.

## ¿Por qué?
Leer y cambiar una parte pequeña del programa permite ver qué parte controla el resultado.

## ¿Para qué?
Repasar C++ desde la compilación hasta el manejo de archivos.

## ¿Cómo?
Haz un ejercicio a la vez. Antes de ejecutar, escribe el resultado que esperas. Si no coincide, anota el primer paso que cambia el resultado.

### P1 · Control de existencias
Modela `Articulo` con `std::string nombre` e `int cantidad`. Recorre un `std::vector<Articulo>` para contar los artículos con cantidad mayor o igual a 5. Prueba 4, 5 y 8; prueba el vector vacío.

### P2 · Archivo de prueba
Lee `existencias.txt` con un `std::ifstream` local y suma sus enteros. Compara un archivo con 4 y 8, uno ausente y uno con la línea `mal` en lugar de un entero. Trabaja con archivos de prueba.

## ¿Cuándo usarlo?
Cuando puedes correr un ejemplo, pero todavía te cuesta modificarlo sin romperlo.

## Comprueba tu práctica
Conserva entradas, salidas y una frase sobre qué cambió entre casos. Prueba el caso esperado y el límite o el caso inválido que se pide. Si te atoras, abre primero las pistas; usa la rectificación para comprobar, no para copiar.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md) · [Índice](README.md)

[C++ Core Guidelines: recursos y duración](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rr-raii)
