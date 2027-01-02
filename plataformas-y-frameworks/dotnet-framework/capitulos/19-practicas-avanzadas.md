# 19 · Prácticas avanzadas

[← Capítulo 18](18-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada editorialmente**

## Antes de empezar: recupera y anticipa

Un equipo mantiene una aplicación de escritorio que recibe avisos y guarda informes. Necesita distinguir éxito técnico de éxito de negocio, proteger datos y demostrar que una extensión es compatible. Recupera [tareas y progreso](13-coordina-tareas-hilos-y-progreso.md), [HTTP](14-usa-http-y-administra-recursos.md), [huellas y secretos](15-protege-datos-y-gestiona-secretos.md) y [compatibilidad](16-conoce-interoperabilidad-y-extensibilidad.md). Diseñarás una entrega verificable sin red ni datos reales.

## Las piezas antes de actuar

- HTTP devuelve un código de estado; 200–299 es éxito HTTP, pero una respuesta sin aviso no debe mostrar uno inventado. Códigos 300 y superiores no cumplen la regla de éxito del ejercicio. Si falla el transporte no se obtuvo respuesta HTTP. El cliente realiza solicitudes; cada respuesta es un recurso que debe liberarse. Usa fichas ficticias, no direcciones web reales.
- Una tarea representa trabajo que puede terminar más tarde. El progreso válido cuenta respuestas procesadas, no solicitudes iniciadas. Separa esa cuenta de los avisos correctos y errores. La interfaz permanece libre mientras espera; no hace falta crear hilos manualmente.
- Una huella SHA-256 compara bytes contra una referencia confiable. No autentica por sí sola el origen. Un token da acceso; no se imprime ni se guarda en un informe. El contrato de una extensión indica plataforma, arquitectura y operaciones compatibles. La coincidencia de nombre no demuestra compatibilidad.
- El formato del informe distingue estado, resultado y límite de la evidencia. Si existe un error, no declara éxito integral.

## Observa, predice y comprueba

Simula tres respuestas: A/200/«Aviso nuevo», B/204/sin texto, C/404/«No encontrado». La regla entrega solo textos no vacíos con código 200–299. Cuenta procesadas, avisos y errores. Supón que no se ha iniciado otra solicitud mientras esperas cada resultado.

<details><summary>Resultado esperado y explicación</summary>

Procesadas 3/3, aviso A, error HTTP C y B sin aviso. 404 contiene texto pero no es aviso válido; 204 es éxito HTTP sin aviso. Cambia C a 299 y texto «Disponible»: ahora C es un aviso. Con 300 no lo es. Usar solo texto no vacío acepta el error original. Usa un cliente gestionado por su propietario y libera cada respuesta cuando termines.

</details>


<details><summary>Mapa visual después de tu predicción</summary>

![Clasifica respuestas → Comprueba integridad → Documenta el cierre](../assets/mapa-19.svg)

</details>

## Tres retos independientes


Conserva tu predicción, decisión, datos y comprobación razonada. En modalidad de diseño no habrá solicitudes HTTP ni binarios ejecutados. Si ya tienes Windows y Framework 4.8 autorizados, puedes implementar después un proveedor simulado que devuelva fichas sin acceder a red. No instales nada.

### Fácil

Lote de cuatro fichas en orden: A/199/«Temporal», B/200/«Listo», C/204/sin texto, D/299/«Cambio». Clasifica avisos válidos, éxitos sin aviso y estados fuera del intervalo de éxito. Repite con E/300/«Otro» y F/fallo de transporte/sin respuesta. Diseña una tabla que indique el progreso tras cada ficha y un resumen separado. **Aceptación:** incluye fronteras 199/200/299/300 y distingue error HTTP de transporte; no pierde 204 ni cuenta todos los textos como avisos.

### Intermedia

Una copia de informe se entrega con datos ficticios. Referencia confiable: bytes en hexadecimal 41 42 (texto AB). Ensayo X: 41 42 0A; Y: 41 42; Z: 42 41. Cada ensayo tiene nombre informe.txt. `0A` es un salto de línea, `41` y `42` representan las letras A y B; hexadecimal es una notación de base 16. Diseña comprobación de SHA-256 contra la referencia, sin sobreescribir los originales. El servicio usa un token ficticio: describe dónde NO debe ir (informe/log/código). **Aceptación:** solo acepta bytes iguales; conserva los tres archivos y distingue integridad de autenticidad.

### Difícil

Una aplicación Framework 4.8 x64 recibe cinco fichas: 200/«A», 204/vacía, 500/«E», 299/«B», fallo de transporte. Tiene tres extensiones con el mismo contrato Exportar: L1 Framework 4.8 x64 origen confiable, L2 Framework 4.8 x86 origen confiable, L3 .NET 8 x64 origen confiable. El destino local nuevo está vacío; el informe debe listar avisos y errores con su identidad, progreso y no contener tokens. Diseña una aplicación por responsabilidades (proveedor de fichas, clasificación, progreso, informe y comprobación de copia). Selecciona candidata, explica qué prueba falta antes de cargarla, entrega tabla de cinco resultados y prueba de copia por bytes. Si cambia una ficha a 300/«B», el informe debe cambiar. **Aceptación:** nunca considera éxito integral si hay fallos; no carga componentes ni expone secretos; explica por qué L2 y L3 no se eligen y prueba el caso mutante.

[Pistas progresivas](../practicas/19-pistas.md) · [Rectifica tu solución](../practicas/19-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. No es una nota acumulativa. Entrega las decisiones, comprobaciones y límites por escrito; si quieres medir el cierre, utiliza la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

- **24 h:** HTTP 299/«A»,300/«B» y 204/sin texto: clasifica.
- **7 días:** referencia bytes 41 0A, recuperación 41; mismo nombre: decisión.
- **30 días:** proceso Framework 4.8 x64, extensiones Framework 4.8 x86 y Framework 4.8 x64 sin procedencia conocida; elige o rechaza y explica.

Consulta las [claves de recuperación](../practicas/19-rectifica-tu-solucion.md#recuperación-después-del-intervalo) después del intervalo. Repite sin consultar la solución y registra qué cambió.

**Validación documental y contraprueba de diseño:** entorno específico pendiente; no se ejecutó el motor ni Framework 4.8. [Detalles](../practicas/19-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Guía de HttpClient](https://learn.microsoft.com/en-us/dotnet/fundamentals/networking/http/httpclient-guidelines) · [SHA256](https://learn.microsoft.com/en-us/dotnet/api/system.security.cryptography.sha256) · [Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview)

[← Capítulo 18](18-practicas-intermedias.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada editorialmente**
