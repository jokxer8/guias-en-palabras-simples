# C++ · Rectifica las evaluaciones acumulativas

[Enunciados](../EVALUACIONES-ACUMULATIVAS.md)

Compara después de intentar. Son soluciones razonadas, no evidencias de ejecución de estas evaluaciones nuevas.

## 01–04

Define `int minutos(int sesiones) { return sesiones * 15; }` y `void acumular(int& total, int cantidad) { total += cantidad; }`. Inicializa el acumulador en cero, recorre sesiones numeradas desde 1 y suma 15 por vuelta; imprime clasificación después del recorrido usando `>= 45`. Para 0, 2 y 3 sesiones, los totales son 0, 30 y 45; solo el último es extenso. Si acumulador no coincide con el retorno, revisa las dos rutas por separado: no es lo mismo pasar un entero que una referencia.

## 05–07

Busca antes de modificar: `std::find(titulos.begin(), titulos.end(), objetivo) != titulos.end()`. Llave existe y Nivel no. Copia el vector y llama `std::sort` sobre la copia: Brocha, Llave, Martillo, sin cambiar Martillo, Llave, Brocha. Una ficha puede ser `struct Ficha { std::string nombre; };`. La clase contiene un entero privado iniciado en 1; su método público verifica si es cero, rechaza en ese caso y disminuye solo si hay unidad. Primer préstamo válido, segundo rechazado. Si la salida tiene dos préstamos válidos, examina el estado antes de cada llamada.

## 08–10

Declara en .hpp la función que recibe la ruta y obtiene el resultado o estado; define en .cpp la apertura de ifstream y el recorrido. Devuelve un estado distinto cuando apertura o lectura fallan. Main llama a la función y comunica resultado. El archivo de tres líneas contiene dos títulos no vacíos; la última línea cuenta aunque no tenga salto final. Archivo vacío es éxito con 0; archivo ausente es error. Verifica `entrada.bad()` y `entrada.eof()` después del bucle. Compila ambas fuentes con g++ -std=c++17 y revisa el primer error; no cambies la forma de la función al reparar el enlace.

Para la nota, usa ofstream en una ruta de prueba elegida y verifica su estado, escribe, usa flush y verifica de nuevo. Al salir del alcance se cierra; esto no demuestra durabilidad física. Si falla apertura, no informes guardado correcto. Registra la diferencia entre el estado de lectura y el de escritura.
