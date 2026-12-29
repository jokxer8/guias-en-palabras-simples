# 11 · Conecta una aplicación y distingue resultados

[← Capítulo 10](10-datos-geograficos-y-motores-de-almacenamiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-replica-particion-y-disponibilidad.md)

## Antes de empezar: recupera y anticipa

Una biblioteca quiere mostrar las unidades de un libro; cero unidades no significa que no exista el libro, y un servidor inaccesible no significa catálogo vacío. Distinguirás conexión, consulta y respuesta. Recupera [filtro por ID](03-filtra-documentos-y-proyecta-campos.md). Para la ruta de código, usa [Python: decisiones](../../../programacion/python/capitulos/04-toma-decisiones-con-if.md) y [entornos de práctica](../../../programacion/python/capitulos/13-crea-un-entorno-de-practica-aislado.md). Para lectura, basta la tabla de estados. Solo un laboratorio local desechable ya disponible y PyMongo compatible instalado; no instales ni conectes cuentas reales por esta práctica.

## Las piezas antes de escribir código

- Un controlador (driver) traduce llamadas de la aplicación al protocolo del motor. Python usa PyMongo; C# dispone de MongoDB Driver para .NET; Java tiene su driver propio, aquí solo panorama. No son código intercambiable. Consulta matrices de compatibilidad del controlador y versión del servidor.
- URI identifica el destino: `mongodb://localhost:27017` apunta a un motor local, no garantiza que esté disponible. `localhost` significa la máquina donde corre la aplicación. Usa solo instancia desechable autorizada y no insertes credenciales en código.
- `MongoClient(..., serverSelectionTimeoutMS=2000)` crea un cliente; el parámetro nombrado limita a 2000 milisegundos la selección del servidor. Crear el objeto no prueba conexión. `client.admin.command("ping")` solicita respuesta; no acredita lectura de una colección. El ejemplo no abre conexiones si ejecutas solo la modalidad conceptual.
- `client["aula_lab"]["libros11"]` selecciona base y colección; corchetes acceden por nombre, punto accede a una propiedad o método. `find_one({"_id": 1})` devuelve un diccionario si existe una coincidencia, o None si no la hay. Un valor 0 dentro del diccionario sigue siendo válido. `is None` compara ausencia; `else` ocurre si la condición no se da.
- `with` delimita uso del cliente y lo cierra al salir. `try:` intenta el bloque; `except PyMongoError:` trata errores del controlador, no los convierte en resultado vacío. Sangría identifica el bloque. `import` incorpora la biblioteca; `from ... import ...` selecciona un nombre de un módulo; no es un comando del cliente mongosh.

## Observa, predice y comprueba

En mongosh (solo esquema nuevo de laboratorio), prepara una vez:
```javascript
use aula_lab
db.libros11.insertMany([{_id:1,unidades:0},{_id:2,unidades:4}])
```
Predice las respuestas para ID 1, 2 y 3, y una consulta que no logra llegar al servidor. Luego lee el programa: escríbelo en un archivo .py si dispones del controlador, no en mongosh. La cadena local requiere que ese servidor haya sido confirmado como desechable.
```python
from pymongo import MongoClient
from pymongo.errors import PyMongoError

try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=2000) as client:
        client.admin.command("ping")
        doc = client["aula_lab"]["libros11"].find_one({"_id": 1})
        if doc is None:
            print("No encontrado")
        else:
            print(doc["unidades"])
except PyMongoError:
    print("Consulta no disponible")
```
<details><summary>Comprueba tu predicción</summary>

Para 1 se espera 0; para 2 se espera 4; para 3, No encontrado. Si ping o lectura falla con un error del controlador, Consulta no disponible. No se debe imprimir cero cuando no se pudo consultar.

</details>

Cambia solo el ID de la búsqueda, no la dirección. Un fallo de importación indica que falta el controlador en el entorno de Python; no es un resultado de base. Si ping falla, confirma destino y disponibilidad con el responsable del laboratorio, sin alterar el servidor. Si ping funciona y lectura no, revisa base, colección y acceso. La selección por ID funciona con campos conocidos; para campos opcionales prepara su contrato antes de acceder. No uses un ping como prueba de autorización ni un error como prueba de ausencia.

<details><summary>Mapa visual después de tu predicción</summary>

![Conectar → Buscar por ID → Distinguir estados](../assets/11-recorrido.svg)

</details>

## Tres retos independientes

Usa únicamente los datos de cada caso. Registra primero tu predicción y su motivo. Entrega tus instrucciones o traza, resultado observado si hay entorno y justificación. No reutilices datos de otro reto.

### Fácil

En libros11F hay 4/unidades 0 y 5/unidades 8. Escribe la parte de consulta y lectura para ID 4, 5 y 6. Aceptación: distingues cero, ocho y ausencia, y seleccionas la colección correcta.

### Intermedia

Una colección nueva libros11I tiene 12/unidades 3 y 13/unidades 0. Traza cuatro intentos: 12,13,14 y excepción PyMongoError durante lectura tras ping correcto. Aceptación: cuatro estados diferenciados, no inventas cantidad ni concluyes acceso por ping.

### Difícil

Un programa imprime «No encontrado» cuando falla la consulta; otro devuelve 0 si no ve documento. Caso libros11D: 21/unidades 0, 22/unidades 7, 23 ausente. Escribe una lógica corregida con los mismos mecanismos del ejemplo; compara las tres solicitudes y una excepción. Aceptación: identifica los dos errores por separado y conserva cero válido.

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 aún no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Esta escala no es una nota sobre 100; si no tienes motor, registra ejecución pendiente.

- **24 h:** 31/unidades 0, 32 ausente: explica las dos respuestas.
- **7 días:** 41/unidades 9, ping correcto y lectura falla: compara antes y después del fallo.
- **30 días:** 51/unidades 0, 52/unidades 1, 53 ausente: diseña dos casos para detectar una política que usa cero para todo fallo.

Consulta las claves de recuperación en la rectificación solo después de tu intento.

La evaluación acumulativa 09–12 se aborda al terminar el capítulo 12; el repaso individual empieza ahora.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/11-rectifica-tu-solucion.md#contraprueba-de-diseño) describe el alcance. El aprendizaje con estudiantes aún no se ha medido.

[Conexión y requisitos](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/connect/) · [Find Documents](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/crud/query/find/) · [Tiempo de espera](https://www.mongodb.com/docs/languages/python/pymongo-driver/current/connect/connection-options/csot/) · [Drivers](https://www.mongodb.com/docs/drivers/)

[← Capítulo 10](10-datos-geograficos-y-motores-de-almacenamiento.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-replica-particion-y-disponibilidad.md)
