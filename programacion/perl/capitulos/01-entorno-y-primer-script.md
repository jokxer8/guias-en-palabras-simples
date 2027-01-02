# 01 · Tu primer script en Perl

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Guardar, ejecutar y modificar un script de Perl que muestre instrucciones en el orden previsto.

### Antes de continuar

**Requisitos:** Ningún conocimiento de programación. Para ejecutar, un editor de texto plano y Perl 5 instalado. Si no está disponible, realiza las predicciones y conserva la ejecución como pendiente.

**Explora antes de empezar:** Una receta escrita en papel no prepara la comida. Alguien tiene que seguir las instrucciones. Con un programa ocurre algo parecido: el editor solo permite escribirlo y Perl ejecuta sus instrucciones.

## Antes de escribir: de archivo a mensaje

Perl 5 es un lenguaje de programación que permite automatizar tareas, procesar texto y crear herramientas. Un **script** es un archivo con instrucciones. No es Raku, que es otro lenguaje.

- El editor permite crear y guardar texto plano, sin formato. Usa una carpeta vacía de práctica; guarda allí el archivo con nombre `aviso.pl`. El punto de la extensión `.pl` separa el nombre de su terminación.
- La **terminal** recibe órdenes escritas. Ábrela en la carpeta de práctica usando la opción de abrir terminal de tu sistema o editor. No escribas código Perl directamente en esa terminal para este ejercicio.
- `perl` es el ejecutable que interpreta las instrucciones. `perl -v` solicita su versión; el guion introduce la opción y hay un espacio entre el ejecutable y la opción. Si no aparece Perl 5, consulta la [guía oficial de instalación](https://www.perl.org/get.html) o trabaja en papel. No necesitas una cuenta.
- `print` muestra texto en la salida normal, generalmente la terminal. Las comillas rectas dobles delimitan el texto; el contenido entre ellas es el mensaje. Dentro de estas comillas, `\n` (barra invertida seguida de n) representa un salto de línea, no los dos caracteres visibles. El punto y coma `;` termina la instrucción.
- El signo `#` fuera de comillas inicia un comentario hasta el fin de la línea: Perl no lo ejecuta. Sirve para dejar una explicación a quien lea el programa.

### ¿Por qué?

Separar el archivo de su ejecución permite cambiar las instrucciones sin confundir lo escrito con el resultado anterior.

### ¿Para qué?

Para mostrar mensajes ordenados y comprobar si el script guardado corresponde con lo que estás intentando ejecutar.

## Del ejemplo a una hipótesis

**Predice primero:** si el script tiene un comentario y dos instrucciones print, cuántas líneas de salida habrá? Qué ocurre si quitamos el salto de la primera instrucción?

<details>
<summary>Ejemplo guiado: escribir, guardar, observar y modificar</summary>

Guarda este contenido en aviso.pl:

~~~perl
# Registro de paquetes
print "Paquete recibido\n";
print "Mesa 4\n";
~~~

Desde la terminal, escribe `perl aviso.pl` y pulsa Enter. El espacio separa el ejecutable del nombre del archivo. Perl lee las instrucciones en ese archivo.

Se espera:

~~~text
Paquete recibido
Mesa 4
~~~

El comentario no aparece; las comillas y el punto y coma tampoco. Retira temporalmente el primer `\n`, guarda y vuelve a ejecutar: ambos mensajes quedan juntos en una línea. Restaura el salto y comprueba de nuevo. Si la salida no cambia al editar, verifica que guardaste el archivo y que la terminal ejecuta aviso.pl de la carpeta correcta.

![Editor guarda aviso.pl; Perl interpreta; terminal presenta líneas.](../assets/mapa-01.svg)

</details>

Si ves un error de escritura, lee primero el nombre del archivo y el número de línea (a veces apunta a la línea siguiente a la causa). Una comilla sin cerrar es una hipótesis; busca parejas de comillas antes de alterar otras instrucciones. Restaura una sola pieza y vuelve a ejecutar.

### ¿Cuándo usarlo?

Usa mensajes para comunicar estados de una tarea sencilla. No confundas una frase impresa con la comprobación real de que una operación ocurrió. Aún no estamos leyendo archivos ni moviendo paquetes.

### Prácticas independientes

En cada caso crea una copia local distinta en la carpeta de prueba, anota primero tu predicción y luego guarda código, comando, salida observada y explicación. No uses datos reales.

#### 1 · Fácil — mensaje y comentario

Escribe un script para mostrar «Fila 8» con un salto de línea y un comentario «control interno». Decide qué signos delimitan el dato y qué texto no debe mostrarse.

**Aceptación:** aparece exactamente el mensaje solicitado terminado en una línea nueva; el comentario no aparece. Explica la diferencia entre instrucción y comentario.

#### 2 · Intermedia — separar avisos

Un tablero necesita mostrar «Puerta abierta» y «Zona 2» en líneas separadas. Crea las dos instrucciones; después altera solo el salto de la primera y registra el contraste. Restaura la versión inicial.

**Aceptación:** compara ambos resultados, demuestra qué cambio modifica la separación sin cambiar los mensajes, y confirma la restauración.

#### 3 · Difícil — orden y diagnóstico

Una biblioteca registra «Prestamo» y «Entrega» en ese orden. Escribe dos instrucciones, ejecútalas en ambos órdenes y decide por qué copiar los mensajes sin considerar su orden daría una evidencia incorrecta. Incidencia: se editó el segundo mensaje en el editor, pero al ejecutar todavía aparece «Entrega». Informa qué comprobarías antes de alterar el código.

**Aceptación:** dos secuencias diferenciadas de líneas y diagnóstico que comprueba guardado y archivo ejecutado; anota el comando y una nueva ejecución tras corregir la causa.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica por qué la terminal no es el mismo lugar que el editor.
- En 24 h: muestra «Reserva 5» y deja un comentario que no aparezca.
- En 7 días: muestra «Inicio» y «Fin» con dos saltos separados; retira el salto del primero y registra la diferencia.
- En 30 días: dos mensajes «Abierto» y «Cerrado» aparecen unidos aunque deben verse separados: construye las dos versiones, encuentra el cambio aislado y restaura la salida de dos líneas.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Marca entorno pendiente por separado.

**Validación:** ejemplo y contrapruebas locales con Perl 5; [registro técnico](../VALIDACION-2027-01-02.md). Aprendizaje de estudiantes pendiente.

Fuentes: [Perlintro](https://perldoc.perl.org/perlintro) · [print](https://perldoc.perl.org/functions/print) · [operadores y cadenas](https://perldoc.perl.org/perlop).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Continuar al capítulo 02](02-escalares-interpolacion-y-operadores.md)
