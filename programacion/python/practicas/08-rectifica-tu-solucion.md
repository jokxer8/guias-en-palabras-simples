# Rectifica tu solución · Capítulo 08

[← Capítulo](../capitulos/08-lee-y-escribe-archivos-de-texto.md) · [Pistas](08-pistas.md)

~~~python
with open("prestamos-practica.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Préstamos: 7")

with open("prestamos-practica.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

print(contenido)
~~~

La salida es Préstamos: 7; la tilde también debe verse al abrir la nota. Cambia 7 por 3 en `write()` y vuelve a ejecutar solo en la carpeta de práctica. El archivo debe contener únicamente Préstamos: 3: `w` reemplaza, no agrega. Si la salida no coincide, verifica el nombre en los dos bloques y la carpeta actual de la terminal.
