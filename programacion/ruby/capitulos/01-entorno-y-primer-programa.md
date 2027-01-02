# 01 · Tu primer mensaje con Ruby

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Escribir, guardar y explicar dos instrucciones que muestran mensajes en orden; distinguir una sesión interactiva de un programa guardado.

### Antes de continuar

**Requisitos:** Ningún conocimiento de programación. Papel y lápiz bastan para predecir. Para probar, utiliza Ruby e IRB ya disponibles en tu entorno de práctica; si no están, consulta la [instalación oficial](https://www.ruby-lang.org/en/documentation/installation/) o sigue la ruta conceptual sin instalar nada.

**Explora antes de empezar:** Imagina dos carteles de una biblioteca: «Abierto» y «Cerrado». Si muestras ambos a la vez, el orden importa. Escribe cómo le indicarías a una persona cuál mostrar primero.

**La regla que vamos a investigar:** Ruby ejecuta las instrucciones de este archivo en orden; el mensaje escrito no equivale a la acción de mostrarlo.

## Antes de escribir: las piezas

Ruby es un lenguaje de programación: tiene reglas para escribir instrucciones que entiende un programa llamado intérprete. Un editor permite escribir y guardar instrucciones; el intérprete Ruby las lee y ejecuta. La terminal es una ventana donde escribes comandos para iniciar programas y ver sus respuestas. No confundas escribir código con ejecutarlo.

- El texto entre comillas rectas dobles, como `"Sala abierta"`, es una cadena de caracteres, o *string*. Las comillas delimitan el mensaje; normalmente no aparecen cuando lo mostramos.
- `puts` es una instrucción (en Ruby, un método disponible sin declarar uno propio). Recibe un valor y lo muestra en la salida, añadiendo un salto de línea si le falta. Un espacio separa el nombre del método del texto que recibe. No imprime la palabra `puts`.
- Una nueva línea del archivo separa las instrucciones sencillas de este capítulo. `#` fuera de comillas inicia un comentario hasta el final de esa línea; Ruby no lo ejecuta. Dentro de las comillas es un carácter del mensaje.
- El archivo `sala.rb` es texto sin formato. El punto separa el nombre y la extensión `rb`, que identifica un archivo de código Ruby. La extensión no ejecuta el archivo.

### ¿Por qué?

Escribir y guardar un programa permite repetir exactamente sus instrucciones. Una sesión interactiva ayuda a descubrir cómo se comporta una expresión, pero no sustituye el archivo guardado.

### ¿Para qué?

Para comprobar qué mensaje aparece, en qué orden y si una edición realmente cambió la ejecución. Estos hábitos sirven para programas más grandes.

## Del ejemplo a una hipótesis

**Predice primero:** Si el archivo muestra primero «Sala abierta» y luego «Llaves entregadas», qué mensaje ocupará la primera línea? Y qué pasaría si el segundo aviso fuera un comentario? Anota ambas predicciones.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

1. En una terminal, escribe `ruby --version` y pulsa Intro. `ruby` es el programa; un espacio separa la opción `--version`, que solicita información de versión. Si no se reconoce, no confundas ese error con un fallo de tu código; no hay intérprete accesible por ese comando.
2. Si también tienes IRB, escribe `irb` en la terminal. IRB (Interactive Ruby) evalúa una expresión y muestra su valor. El indicador de entrada, por ejemplo `irb(main):001>`, lo genera IRB; no lo copies. Escribe solo `"Sala abierta"` y observa cómo IRB presenta el texto evaluado. Ahora escribe `puts "Sala abierta"`: aparece una línea de salida; IRB puede mostrar además `=> nil` (el valor devuelto por el método, no otro mensaje tuyo). El signo `=>` es la forma en que IRB señala ese valor; `nil` expresa ausencia de valor útil. Escribe `exit` para cerrar la sesión.
3. En el editor guarda este texto exacto como `sala.rb` en una carpeta de práctica vacía. No uses ningún archivo personal. Abre la terminal en esa carpeta mediante la opción de abrir terminal de tu sistema/editor. En Windows, si el explorador ofrece Abrir en Terminal sobre la carpeta, usa esa opción; en Linux puedes consultar [cómo confirmar la carpeta actual](../../../sistemas-operativos/linux/capitulos/06-archivos-y-actualizaciones.md) sin ejecutar las secciones de actualización. Si no puedes situarte en la carpeta de prueba, utiliza la ruta conceptual.

~~~ruby
puts "Sala abierta"
# Aviso para las personas que atienden
puts "Llaves entregadas"
~~~

4. En la terminal ejecuta `ruby sala.rb`: el espacio separa el intérprete del nombre del archivo que va a leer. La salida prevista tiene dos líneas:
   
~~~text
Sala abierta
Llaves entregadas
~~~

El comentario no aparece. Intercambia ambas instrucciones y guarda: al repetir el mismo comando las líneas deben invertirse. Comenta temporalmente la segunda instrucción añadiendo `#` al inicio; al ejecutar solo aparece la primera. Restaura después las dos instrucciones y verifica su orden original.

![El editor guarda sala.rb; Ruby ejecuta las instrucciones; la terminal muestra dos líneas, sin el comentario.](../assets/mapa-01.svg)

**Diagnóstico:** Si la terminal dice que no encuentra `sala.rb`, revisa la carpeta y la extensión real (algunos editores guardan .rb.txt). Si falta una comilla final, el intérprete señalará un problema de escritura. En una copia desechable elimina la última comilla, compara el mensaje de error y restáurala. Si solo ves un resultado antiguo, verifica el archivo guardado y el nombre ejecutado; no des por hecho que IRB lee tus cambios automáticamente.

</details>

### ¿Cuándo usarlo?

Usa IRB para explorar instrucciones breves; el archivo guardado para repetir y documentar un proceso. Un mensaje correcto no demuestra que todas las reglas futuras del programa funcionen.

### Prácticas independientes

En cada reto entrega el archivo o instrucciones escritas, una predicción anterior a la ejecución, salida real o predicha identificada, y explicación. Solo usa `puts`, comillas, líneas y comentarios. Si falta Ruby registra ejecución pendiente.

#### 1 · Fácil — comprensión

En un archivo `turno.rb` muestra exactamente «Turno 7». Explica cuáles caracteres delimitan la cadena y cuáles pertenecen a ella. Haz una segunda versión con «Turno 8».

**Aceptación:** Una línea con el texto exacto en cada versión; el cambio del número debe verse sin imprimir comillas.

#### 2 · Intermedia — transferencia

Un aviso de caja necesita mostrar «Entrega #4» y luego «Recibo listo». Incluye en otra línea un comentario «Verificar caja» que no se muestre. Cambia el orden de los mensajes, sin perder ninguno ni mostrar el comentario.

**Aceptación:** Dos líneas en cada versión, orden invertido; el carácter # del primer mensaje se mantiene, el del comentario no se muestra.

#### 3 · Difícil — creación y diagnóstico

Un cartel muestra «Puerta abierta» y «Revisión pendiente». El operador quiere cambiar el segundo a «Revisión aprobada», pero afirma que sigue viendo el aviso anterior. En una copia `cartel.rb`, crea ambos mensajes iniciales y luego la edición. Diseña una comprobación para distinguir entre editar sin guardar y ejecutar un archivo distinto. No supongas cuál fue el origen.

**Aceptación:** Dos salidas documentadas; la primera línea permanece intacta. Identifica cómo comprobarías el archivo guardado y el comando, con al menos dos hipótesis y una prueba para descartarlas.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica la diferencia entre una expresión de IRB y un archivo que muestra texto; registra qué paso comprobaste.
- En 24 h: prepara `mesa.rb` con «Mesa 2» y cambia a «Mesa 5» sin cambiar el método.
- En 7 días: escribe «Pedido #9» y «Preparado», con un comentario intermedio que no aparezca; vuelve a invertir los mensajes.
- En 30 días: un archivo `turno.rb` sigue mostrando «Turno 2» cuando editaste «Turno 9». Construye dos archivos de prueba con esos mensajes, decide qué ejecutar para distinguirlos y conserva ambos resultados.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** ejemplos y contracasos revisados con la documentación de Ruby; intérprete e IRB no disponibles en el entorno editorial, ejecución pendiente. [Registro de comprobación](../VALIDACION-2027-01-02.md). Aprendizaje observado pendiente.

Fuentes: [Ruby en veinte minutos](https://www.ruby-lang.org/en/documentation/quickstart/) · [puts](https://docs.ruby-lang.org/en/master/Kernel.html#method-i-puts) · [manual Ruby](https://docs.ruby-lang.org/en/).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 explico y adapto. Registra aparte si ejecutaste realmente.

[Continuar al capítulo 02](02-variables-numeros-y-texto.md) después de intentar las prácticas.
