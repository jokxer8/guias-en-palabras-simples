# 01 · Qué es Rails y cómo viaja una petición

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-entorno-y-primer-recurso.md)

Cuando consultas el horario de una biblioteca en tu teléfono, la pantalla no necesariamente contiene por sí misma todos los horarios. Puede pedir información a otra computadora y presentar lo que recibe. Rails permite construir el programa que responde a esas peticiones. Hoy separaremos esos trabajos antes de escribir una aplicación.

**Capacidad:** distinguir navegador, servidor, petición, respuesta, lenguaje y framework; explicar quién decide los datos, quién coordina y quién los presenta. No necesitas saber programar ni instalar nada para completar los retos.

**Explora primero:** Si el cartel dice que quedan dos mesas libres pero la lista de reservas dice que no queda ninguna, qué información comprobarías primero y qué pieza debería realizar la corrección?

## Las piezas que vas a usar

- El **navegador** es el programa que tú utilizas para consultar páginas. El **servidor** es un programa que escucha peticiones y devuelve respuestas. Puede ejecutarse en la misma computadora durante una práctica.
- **HTTP** es un conjunto de reglas para intercambiar peticiones y respuestas. Una petición lleva una dirección y una intención; `GET` es la intención habitual de leer. Una respuesta incluye un estado, como 200 (la petición fue atendida con éxito) o 404 (no se encontró lo solicitado), y puede incluir contenido.
- **HTML** describe la estructura de la página; el navegador interpreta sus etiquetas. En `<p>Abierto</p>`, el signo menor y mayor delimitan la etiqueta de párrafo; la barra de cierre indica dónde termina. Se muestra Abierto, no las etiquetas. CSS cambia la presentación; JavaScript puede manejar interacción en el navegador. Hoy no los escribiremos.
- **Ruby** es un lenguaje, es decir, reglas para dar instrucciones a la computadora. Un **framework** ofrece piezas ya organizadas para resolver un tipo de problema; Ruby on Rails es un framework escrito en Ruby, no un navegador ni otro lenguaje.
- **MVC** divide responsabilidades: el modelo representa los datos y sus reglas; la vista prepara la presentación; el controlador interpreta la petición, coordina lo necesario y elige la respuesta. En una aplicación real la ruta dirige la petición a un controlador; la vista puede no intervenir si este responde con texto directamente.

![Petición al servidor, coordinación MVC y respuesta al navegador](../assets/mapa-01.svg)

## Construye una respuesta con tarjetas

Imagina un tablón de salas. Tenemos estas tarjetas en papel; los datos son ficticios. Una ruta relaciona una dirección con un trabajo concreto. El valor de capacidad es un número de plazas y ocupadas es el número reservado. Las plazas libres son capacidad menos ocupadas. La vista muestra el resultado que recibe.

| Tarjeta | Contenido |
|---|---|
| Petición | GET /sala |
| Ruta | /sala conduce al controlador de sala |
| Modelo | capacidad 5; ocupadas 2; regla: libres = capacidad menos ocupadas |
| Controlador | pide libres al modelo y envía ese número a la vista |
| Vista | párrafo «Plazas libres: [número recibido]» |
| Respuesta | estado 200 y párrafo HTML |

La barra inicial de `/sala` indica la ruta de la página dentro del sitio. La expresión entre corchetes en la tarjeta de vista es un hueco para rellenar, no código Ruby.

**Predice:** qué pasa si mañana hay cinco ocupadas? Y si solo cambia el color del cartel? Anota los dos resultados y la pieza que debe cambiar.

<details>
<summary>Después de predecir: sigue la información</summary>

Con cinco plazas y dos ocupadas quedan tres libres. Cuando son cinco ocupadas, quedan cero. El modelo calcula el número; el controlador lo obtiene y la vista lo presenta. Cambiar el color es presentación, no una nueva regla de disponibilidad. Si la vista escribiera siempre «3», el primer caso parecería correcto pero el segundo descubriría el defecto. Una nueva petición por una ruta inexistente no debe fabricar información sobre la sala; el ejemplo conceptual predice 404 si no hay ruta ni recurso.

</details>

## Reconoce una instrucción Ruby

Este fragmento muestra solo un texto en una terminal (ventana que recibe instrucciones); no crea página ni servidor. `puts` pide a Ruby imprimir un texto y terminar la línea. Las comillas dobles delimitan el texto; no se imprimen. El dato entre paréntesis se entrega a la instrucción. Puedes guardar tu ejemplo en un editor de texto como aviso.rb; el sufijo .rb identifica código Ruby. En un entorno Ruby ya preparado, el comando `ruby aviso.rb` pide al intérprete leer ese archivo. Es opcional: los retos no dependen de ejecutarlo.

**Predice:** si solo sustituyes «Sala abierta» por «Sala cerrada», qué verías y dónde?

```ruby
puts("Sala abierta")
```

<details>
<summary>Después de predecir: salida esperada</summary>

Una línea «Sala abierta» en la terminal; al cambiar la cadena, «Sala cerrada». Restaurar la cadena recupera el primer texto. No hay dirección web, estado HTTP ni HTML. Ruby es la herramienta para escribir esas instrucciones; Rails proporciona la organización que practicaremos a continuación.

</details>

## Si algo no encaja

Si las plazas siempre aparecen iguales, contrasta las tarjetas del modelo con dos datos distintos y comprueba el número transferido a la vista. Si la vista recibió el correcto pero presenta otro, arregla la presentación; si el modelo calculó mal, corrige esa regla y conserva el diseño. Si el navegador muestra 404, comprueba la dirección y ruta antes de tocar los datos. Las tarjetas son un modelo explicativo, no una ejecución de Rails.

## Prácticas independientes

Anota predicción, razonamiento y comprobación antes de consultar pistas.

- **Fácil · Librería:** separa navegador, servidor, Ruby, Rails y HTML en este escenario: hay un programa que escucha, usa Ruby para instrucciones y Rails para organización, devuelve un párrafo y otra aplicación lo dibuja. Entrega cinco roles y decide si un único cartel fijo necesita Rails. Criterio: no equiparar lenguaje, protocolo ni framework.
- **Intermedia · Huerto:** ruta /huerto; capacidad 8 semilleros, ocupados 3. Otro día ocupados 8. Con la regla de plazas libres anterior, construye tarjetas MVC y traza ambas peticiones GET. Entrega modelo, controlador, vista y las dos respuestas razonadas; explica dónde cambiarías únicamente el aspecto. Criterio: ambos datos determinan el resultado sin hardcodear una cifra.
- **Difícil · Exposición:** solo existe la ruta /exposicion. El controlador pide libres al modelo y entrega el dato a la vista. Capacidad 6; primero hay 1 ocupada, luego 6. El registro dice que el modelo devuelve 5 y 0, que el controlador entrega 5 y 0, pero las dos páginas dicen «5 libres». Una petición a /expo devuelve 404. Identifica dos fallos o límites distintos, repara la vista conceptual sin cambiar datos ni controlador, y decide si /expo puede arreglarse editando HTML. Entrega traza antes/después para ambas ocupaciones y la petición incorrecta. Criterio: reparar la causa con ambas ocupaciones y distinguir ruta inexistente de datos erróneos.

[Pistas graduales](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra tu autonomía [0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía) por separado de cualquier ejecución.

- **24 h:** una petición GET /aviso devuelve 200 y un párrafo «Abierto». Identifica quién pide, quién responde y qué interpreta HTML.
- **7 días:** capacidad 9, ocupados 4 y después 9. Traza el resultado por MVC y explica por qué cambiar la vista no debe modificar el modelo.
- **30 días:** ruta /agenda existente; /agenda2 devuelve 404. El registro del modelo es 2 pero el cartel dice 4. Decide qué verificar primero en cada petición; señala datos insuficientes para localizar exactamente la segunda causa.

[Rectifica los repasos después del intento](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01). La evaluación acumulativa se realizará tras el capítulo 04, no antes.

**Fuentes:** [Inicio de Rails](https://guides.rubyonrails.org/getting_started.html), [rutas](https://guides.rubyonrails.org/routing.html), [Ruby](https://www.ruby-lang.org/en/documentation/), consultadas 02/01/2027. **Comprobación:** revisión documental y contraste lógico de tarjetas; ejecución de Ruby/Rails y observación estudiantil pendientes.

[Siguiente: prepara un entorno y pide tu primer recurso](02-entorno-y-primer-recurso.md).
