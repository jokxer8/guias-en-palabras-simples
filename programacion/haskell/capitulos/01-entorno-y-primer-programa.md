# 01 · Entorno y primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Objetivo observable:** distingue una expresión que entrega un valor de un programa que muestra un mensaje; prepara, guarda y vuelve a comprobar un archivo sencillo.

**Requisitos:** ninguno. Puedes anticipar cada resultado en papel. Para comprobarlo, usa un entorno Haskell de práctica ya disponible; no necesitas conocimientos de otro lenguaje.

## De una idea a una regla

Imagina una mesa de ayuda donde se entregan turnos. Antes de automatizarla, queremos comprobar una cuenta de turnos y mostrar un aviso. Haskell es un lenguaje de programación funcional: en muchos programas describes transformaciones que reciben valores y devuelven resultados. Una función pura no modifica el mundo exterior y, para una misma entrada, entrega el mismo resultado. Mostrar un aviso es una acción distinta: produce un efecto visible. Haskell permite expresar ambas cosas, pero procura distinguirlas.

Una **expresión** es una combinación de valores y operaciones cuyo resultado puede calcularse. Por ejemplo, `4 + 3` usa dos números y el signo más para sumarlos. Una **instrucción de terminal** inicia una herramienta; no es necesariamente una expresión Haskell.

## Dónde trabajaremos

- **Editor:** una aplicación donde escribes y guardas texto. El sufijo `.hs` identifica un archivo fuente Haskell.
- **Terminal:** un lugar donde escribes instrucciones para iniciar herramientas. GHC es el compilador encargado de traducir código Haskell y comprobar tipos (clases de datos, que estudiaremos en 02). GHCi es su entorno interactivo, donde puedes evaluar expresiones y obtener respuesta.
- **Laboratorio opcional:** si ya tienes GHC, abre una terminal dentro de una carpeta vacía creada para la práctica e introduce `ghci` (nombre de la herramienta, sin signos delante). Si no está instalado, consulta la [documentación oficial](https://www.haskell.org/documentation/) o su [Playground oficial](https://play.haskell.org/) para trabajar con código ficticio en el navegador. No necesitas enviar datos personales. Los comandos interactivos de GHCi no se escriben dentro del editor web; usa la alternativa de archivo completo que verás abajo. El entorno web puede cambiar.

![Recorrido: regla, GHCi, archivo y aviso visible](../assets/mapa-01.svg)

## Ejemplo guiado por etapas

1. Al abrir GHCi verás un indicador de espera parecido a `ghci>`. No escribas ese indicador: solo escribe la expresión.
2. Antes de pulsar Enter, anota cuánto da `4 + 3`. Escríbela en GHCi:

~~~haskell
4 + 3
~~~

<details><summary>Comprueba tu predicción</summary>

El valor esperado es 7. Si cambias el primer número a 6, el resultado esperado es 9. No has mostrado un mensaje desde un programa: la herramienta te presentó el valor de la expresión.

</details>

3. Ahora vamos al editor. Antes de escribir el archivo, reconoce sus piezas: `main` es el nombre de la acción por donde entra este programa; `=` define qué acción corresponde a ese nombre, no es una instrucción para cambiarlo cada vez. `putStrLn` es una acción preparada para mostrar un texto y terminar la línea. Las comillas dobles rectas delimitan ese texto; no se imprimen. El espacio tras `putStrLn` separa el nombre de la acción del texto que recibe.

Predice qué letras aparecerán en pantalla. Guarda el archivo como `Main.hs` (sin añadir `.txt`) en tu carpeta de práctica:

~~~haskell
main = putStrLn "Mesa abierta"
~~~

4. En GHCi escribe `:load Main.hs`. El signo dos puntos indica una orden del entorno, no código del archivo; `load` carga el archivo cuyo nombre se escribe a continuación. Comprueba que se cargó sin error y escribe `main` para ejecutar la acción. Si usas Playground, coloca únicamente el programa del archivo y activa su control de ejecución.

<details><summary>Comprueba la salida</summary>

Se espera una línea con Mesa abierta, sin comillas. Cambia el texto a Mesa cerrada y guarda el archivo. Para ver el cambio, GHCi necesita `:reload` (orden de volver a cargar el archivo guardado); comprueba que la carga fue correcta y ejecuta `main` de nuevo. En el Playground vuelve a ejecutar el código actualizado.

</details>

Una expresión pura sirve para calcular reglas sin depender de efectos externos; usa una acción de salida cuando alguien necesita recibir el resultado. Probar en GHCi es cómodo para explorar; guardar el archivo permite repetir el trabajo.

## Cuando algo no sale bien

- Si GHCi no arranca, confirma que la herramienta está disponible. No confundas un error del entorno con un error de Haskell.
- Si `:load` no encuentra `Main.hs`, verifica el nombre, extensión y carpeta desde el editor y la terminal. No pruebes con archivos ajenos.
- Si olvidaste la comilla final, la carga puede fallar con un mensaje de sintaxis. Lee la ubicación, cierra el texto y comprueba una nueva carga antes de ejecutar.
- Si ves el aviso anterior, comprueba edición guardada, recarga satisfactoria y ejecución de `main`; no atribuyas el resultado viejo al texto nuevo.

Para terminar la sesión de GHCi, escribe `:quit`: los dos puntos indican de nuevo una orden del entorno.

## Prácticas independientes

Registra la predicción antes de probar. Si no dispones del entorno, escribe una solución y una explicación en papel; deja la ejecución pendiente.

### Fácil

Un estante tiene 6 cajas pequeñas y 5 grandes. Escribe una expresión de suma en GHCi, sin usar mensajes, y repite si llegan 2 cajas grandes más. Entrega las dos expresiones, predicciones y explicación. Se acepta si ambas sumas reflejan las cantidades y distingues el resultado de un aviso.

### Intermedia

Un punto de atención requiere el aviso «Turno disponible». Prepara un archivo de prueba llamado Main.hs con una única acción principal. Luego cambia el aviso por «Turno ocupado». Entrega las dos versiones, predicciones y, si tienes entorno, ambas salidas. Se acepta si los avisos coinciden exactamente con el texto de cada versión y explicas cuándo guardar y recargar.

### Difícil

Una compañera guardó el archivo que antes mostraba «Fila A» y ahora contiene «Fila B», pero en la sesión interactiva sigue apareciendo Fila A. Diseña una comprobación usando únicamente el archivo y las órdenes aprendidas. Entrega hipótesis, procedimiento y evidencia que distinguiría versión vieja de nueva. Se acepta si confirmas la carga correcta antes de ejecutar y diferencias un resultado antiguo de un error al cargar.

[Ver pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

## Comprueba tu autonomía

- En 24 h: calcula 8 + 2 y después 8 + 4; explica qué cambió.
- En 7 días: escribe un aviso «Entrada 3» y reemplázalo por «Entrada 4»; guarda y comprueba ambas versiones.
- En 30 días: recibes el mensaje «Puerta abierta» aunque crees haber escrito «Puerta cerrada»; prepara dos archivos ficticios en carpetas separadas y explica cómo distinguir cuál cargaste antes de ejecutar.

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Estado del entorno y aprendizaje observado se registran aparte.

**Validación:** revisión documental y razonamiento de los casos. GHC/GHCi no disponibles en el entorno de preparación; ejecución y aprendizaje observado pendientes. [Registro de evidencia](../VALIDACION-2027-01-02.md).

Fuentes: [Documentación oficial](https://www.haskell.org/documentation/) · [GHCi, manual de usuario](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/ghci.html) · [Playground](https://play.haskell.org/).

[Continuar al capítulo 02](02-valores-tipos-y-funciones.md) después de intentar las prácticas.
