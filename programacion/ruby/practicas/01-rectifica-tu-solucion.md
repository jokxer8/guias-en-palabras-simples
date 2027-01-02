# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-entorno-y-primer-programa.md) · [Capítulos](../capitulos/README.md)

Abre la respuesta tras tu intento. Las salidas son previstas documentalmente; no constituyen ejecución de Ruby.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

~~~ruby
puts "Turno 7"
~~~

Espera una línea, Turno 7. Cambia únicamente el 7 por 8; espera Turno 8. Las comillas y el nombre del método no aparecen. Si se muestran las comillas, revisa si estás observando la representación devuelta por IRB en lugar de ejecutar puts. Guarda el archivo y prueba de nuevo con Turno 9.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

~~~ruby
puts "Entrega #4"
# Verificar caja
puts "Recibo listo"
~~~

La salida contiene Entrega #4 y Recibo listo, en ese orden. Al intercambiar las dos llamadas espera Recibo listo y Entrega #4. Si desaparece el numeral, comprueba si lo escribiste fuera de las comillas. El comentario se admite antes, entre o después de las llamadas siempre que ocupe su propia línea. Repite con Entrega #8 y conserva el numeral.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

~~~ruby
puts "Puerta abierta"
puts "Revisión pendiente"
~~~

Después de comprobar las dos líneas, actualiza el archivo:

~~~ruby
puts "Puerta abierta"
puts "Revisión aprobada"
~~~

La primera línea no cambia. La segunda pasa de Revisión pendiente a Revisión aprobada. Ante una salida antigua: 1) guarda y vuelve a abrir cartel.rb para ver si el texto nuevo quedó en el disco; 2) abre la terminal desde esa carpeta y confirma que ejecutas ruby cartel.rb, no otro nombre o archivo homónimo de otro directorio. Si una hipótesis se descarta, prueba la otra sin borrar archivos. Comprueba de nuevo la primera línea. La prueba no establece por sí sola qué le ocurrió a otra persona.

</details>

Registra la ayuda utilizada. **Nuevo intento:** cambia el segundo mensaje a Revisión en curso y demuestra que la primera línea sigue siendo Puerta abierta.
