# 02 · Prepara un entorno y pide tu primer recurso

[← Anterior](01-que-es-rails-y-la-web.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

En la lección anterior seguimos una petición con tarjetas. Ahora aprenderemos a reconocer las herramientas necesarias, iniciar una aplicación de práctica y comprobar una respuesta de solo lectura. No necesitas una base con información personal ni un servidor de Internet.

**Capacidad:** reconocer un entorno compatible, escoger el proyecto y dirección correctos y comprobar que un recurso distinto o inexistente no produce el mismo resultado. **Ruta conceptual:** simula las peticiones con fichas. **Laboratorio opcional:** utiliza solo un entorno descartable ya equipado y autorizado; [preparación](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza antes de escribir

| Pieza | Función |
|---|---|
| Ruby | Intérprete que ejecuta instrucciones Ruby. |
| Gem | Paquete de código reutilizable; Rails se distribuye así. |
| Bundler | Herramienta que mantiene las versiones de paquetes que requiere un proyecto. |
| Gemfile y Gemfile.lock | Lista de requisitos y versiones concretas resueltas, respectivamente. |
| Terminal y editor | La terminal ejecuta comandos; el editor modifica archivos de texto. |
| Servidor de desarrollo | Escucha peticiones del navegador. La dirección 127.0.0.1 (loopback) solo apunta al propio equipo; 3000 es un puerto, identificador numérico del servicio. |

La guía oficial para Rails 8.1 exige Ruby 3.2 o posterior; comprueba también la compatibilidad exacta de la versión instalada. No copies instrucciones de Rails 5 del libro histórico para instalar una aplicación nueva. En una carpeta que no contiene un proyecto real, revisa las versiones. `--version` es una opción de consulta (dos guiones indican aquí su nombre largo). Cada línea es un comando que se escribe sin el símbolo del indicador de terminal.

```sh
ruby --version
rails --version
bundle --version
```

Si falta una herramienta o falla un comando, no instales nada automáticamente; conserva el registro y trabaja con las fichas. `rails new cartel_prueba` generaría una carpeta con estructura inicial y puede instalar dependencias; no lo ejecutes sin un laboratorio preparado que permita esa operación. Para esta prueba usa un proyecto Rails 8.1 desechable ya creado, llamado cartel_prueba. En la terminal, `cd cartel_prueba` entra en esa carpeta (solo si estás en su carpeta superior). En el editor, abre el mismo proyecto.

## Tu primer recurso de solo lectura

En `config/routes.rb`, Rails registra las direcciones que acepta. `app/controllers` contiene archivos del controlador. Hoy solo relacionamos una dirección con una respuesta fija, sin modelo ni vista HTML; veremos los detalles en el siguiente capítulo.

| Escritura | Qué significa aquí |
|---|---|
| `Rails.application.routes.draw do` | Pide a Rails abrir el bloque donde se declaran las rutas; los puntos acceden a piezas de la aplicación; do inicia y end termina ese bloque. |
| `get "/aviso", to: "avisos#mostrar"` | Declara que GET /aviso llega al controlador Avisos en su acción mostrar. Las comillas delimitan cadenas; coma separa los argumentos; `to:` nombra el destino. Dentro de la cadena, # separa controlador y acción, no es comentario. |
| `class AvisosController < ApplicationController` | Define una clase de controlador (una pieza de código con comportamiento); < significa que aprovecha el controlador base de Rails, no una comparación numérica. |
| `def mostrar` | Inicia una acción con nombre mostrar; el primer end cierra esa acción y el segundo cierra la clase. |
| `render plain: "Sala disponible"` | Solicita la respuesta directamente como texto plano. plain: nombra el formato y la cadena contiene el texto; no se necesita una vista HTML. |

![Del proyecto y la ruta a un recurso visible en el propio equipo](../assets/mapa-02.svg)

**Predice:** si cambias solo el texto de la acción, cambiará la dirección? Si pides una ruta distinta que no hemos registrado, debe ver lo mismo?

En el proyecto de práctica, conserva los archivos originales de la plantilla. Para este caso, añade la línea get dentro del bloque existente de `config/routes.rb` en vez de duplicar bloques. El bloque mínimo, sin las otras rutas de la plantilla, es:

```ruby
Rails.application.routes.draw do
  get "/aviso", to: "avisos#mostrar"
end
```

Crea `app/controllers/avisos_controller.rb` con este contenido (la sangría ayuda a leer qué va dentro de cada bloque, aunque Ruby usa end para cerrarlo):

```ruby
class AvisosController < ApplicationController
  def mostrar
    render plain: "Sala disponible"
  end
end
```

Desde la terminal, dentro del proyecto, el script `bin/rails` utiliza las versiones de su aplicación. `db:prepare` prepara las bases de desarrollo y prueba configuradas por ese proyecto: ejecútalo solo cuando has comprobado que esas bases son SQLite locales y descartables, no una conexión externa. `server` arranca el servidor de desarrollo; `-b` fija la dirección de escucha y `-p` el puerto. Los guiones simples indican opciones cortas. No configures una dirección que exponga el servicio a otros dispositivos.

```sh
bin/rails db:prepare
bin/rails server -b 127.0.0.1 -p 3000
```

Con el proceso activo, escribe `http://127.0.0.1:3000/aviso` en la barra del navegador. `http://` indica el protocolo; dos puntos delante de 3000 separan el puerto y /aviso identifica el recurso. En la ficha conceptual, sigue el mismo recorrido. Solicita después /aviso-inexistente-prueba (comprueba que no sea una ruta de la plantilla). Anota el cuerpo y estado HTTP mediante las herramientas de red del navegador si las tienes disponibles, o predice ambos en papel. Para detener el proceso vuelve a su terminal y presiona Ctrl+C.

<details>
<summary>Después de predecir: resultado esperado</summary>

GET /aviso debe devolver 200 y «Sala disponible». La dirección no cambia cuando modificas solo la cadena a «Sala cerrada»; ese recurso debería devolver el nuevo texto. La ruta inexistente debe devolver 404, incluso si la pantalla de error de desarrollo es más elaborada. Volver a «Sala disponible» permite comprobar restauración. Estos son resultados esperados revisados documentalmente, no una ejecución de Rails registrada.

</details>

## Si algo no funciona

Si el servidor no inicia, lee la primera causa útil del error: carpeta incorrecta, dependencia ausente o puerto ocupado. No cierres procesos ajenos; si el puerto lo ocupa otro servicio, detén tu intento o escoge otro puerto local documentado y verifica la URL correspondiente. Si aparece 404, comprueba la ruta y que estás en el proyecto correcto. Si aparece error de controlador, verifica la correspondencia entre el archivo, clase y acción. Si cambias únicamente el texto sin arreglar una ruta desalineada, no resolverás 404. Nunca desactives controles de seguridad para que el ejemplo funcione.

## Prácticas independientes

Trabaja con fichas si falta el entorno. Registra estado real o esperado y una justificación; no uses información privada.

- **Fácil · Versiones:** laboratorio A informa Ruby 3.1 y Rails 8.1; B informa Ruby 3.3 y Rails 8.1, Bundler visible; C no encuentra rails. Elige cuál cumple la base de versiones descrita, qué falta confirmar y qué harías si no puedes instalar. Entrega tres decisiones justificadas sin ejecutar instalaciones.
- **Intermedia · Turno:** adapta el patrón a GET /turno, mismo controlador Avisos y acción mostrar. El texto inicial es «Turno 4», luego «Turno 7». Entrega el cambio de ruta, las dos cadenas y trazas antes/después para /turno y /aviso, supuesto que solo se registró /turno. Criterio: nuevo texto por la misma ruta y distinguir la que desapareció; conserva la restricción de solo lectura.
- **Difícil · Dos errores:** proyecto desechable tiene solo `get "/panel", to: "avisos#mostrar"` y acción mostrar que devuelve «Mesa 2». Un alumno visita /aviso y recibe 404, luego /panel y recibe el mensaje, pero desea «Mesa 5». Debe conservar /panel y no crear otra ruta. Entrega diagnóstico separado, reparación mínima del dato, tres comprobaciones (ruta válida antes y después; ruta inexistente) y cómo detectar que el navegador apuntaba al puerto incorrecto. Criterio: no modificar indiscriminadamente ruta y clase, no inventar una causa si el puerto no se comprobó.

[Pistas graduales](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra autonomía [0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), resultado previsto o ejecutado y decisiones.

- **24 h:** dirección http://127.0.0.1:3000/horario. Separa protocolo, dirección, puerto y ruta.
- **7 días:** /estado conduce a Avisos mostrar; texto «Abierto», luego «Cerrado». Decide qué archivo cambia y qué petición conservar.
- **30 días:** servidor de prueba en puerto 3010, ruta /agenda. El alumno solicita 3000/agenda y observa otra aplicación. Decide qué corregir sin detenerla; comprueba /agenda y /inexistente en el puerto correcto.

[Rectifica los repasos después del intento](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-02).

**Siguiente (pendiente):** 03 · Rutas, verbos HTTP y controlador. La evaluación del módulo inicia tras 04.

**Fuentes:** [Inicio de Rails](https://guides.rubyonrails.org/getting_started.html), [línea de comandos](https://guides.rubyonrails.org/command_line.html), [rutas](https://guides.rubyonrails.org/routing.html), consultadas 02/01/2027. **Comprobación:** documental, modelo de despacho aislado; ejecución real de Rails y observación pedagógica pendientes.
