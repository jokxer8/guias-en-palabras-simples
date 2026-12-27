# 01 · Distingue el lenguaje, la biblioteca y el CLR

[Preparación inicial: lectura o laboratorio](../PREPARA-TU-ENTORNO.md)

[← Portada](../README.md)

Imagina que recibes una aplicación de escritorio que un compañero dejó funcionando en Windows. Te dicen que está hecha en C#, pero eso no te explica todavía qué necesita para arrancar. C# es el idioma de sus instrucciones; .NET Framework aporta el entorno donde se ejecutan. Vamos a reconocer estas piezas antes de abrir un proyecto.


### Antes de continuar

**Requisitos:** Una hoja para distinguir capas. La ejecución en Windows se prepara en la lección 02, no se exige en esta primera lectura.

**Explora antes de aprender:** Distingue lenguaje de aplicación y plataforma de ejecución sin requisitos previos. Escribe lo que imaginas; no se espera vocabulario técnico todavía. Compáralo con la explicación de este mismo capítulo.

**La regla que vamos a investigar:** Destino, runtime y lenguaje son capas distintas.

## Las piezas que vas a usar

- **Lenguaje:** conjunto de reglas con las que escribimos instrucciones. C# se pronuncia «C sharp»; no es una aplicación, ni un motor de datos.
- **Compilador:** revisa las instrucciones y las convierte en un formato intermedio (IL) que entiende el entorno. Si falta una regla del lenguaje, la compilación puede fallar sin producir un ejecutable nuevo.
- **CLR** (Common Language Runtime): entorno que administra la ejecución, la memoria y otras tareas. Convierte código intermedio a instrucciones nativas cuando corresponde.
- **Biblioteca de clases:** piezas reutilizables, por ejemplo, mostrar texto, manejar fechas o abrir archivos. Una clase agrupa datos y comportamientos.
- **Framework:** conjunto de estas herramientas y reglas de trabajo. .NET Framework está ligado a Windows; .NET moderno es otra familia de plataforma que admite varios sistemas. Los números 4.8 y 8 no representan dos ediciones equivalentes: uno corresponde a .NET Framework y el otro a .NET moderno.
- **Proyecto y destino:** proyecto es una carpeta con código y configuración; destino es la plataforma para la que se construye. El entorno integrado Visual Studio combina editor, compilador y herramientas de diagnóstico. El componente de ejecución permite abrir una aplicación existente, pero el paquete de desarrollo incluye referencias necesarias para construirla.


### ¿Por qué?

Saber escribir C# no basta para abrir cualquier programa escrito en C#. Debes conocer qué biblioteca, versión y sistema operativo espera.

### ¿Para qué?

Para elegir herramientas y evitar tratar una aplicación que apunta a .NET Framework como si fuera una aplicación moderna.

## Del ejemplo a una hipótesis

**Predice primero:** Ana mantiene una app antigua Windows; Bruno inicia una app multiplataforma. Propón destino y componentes antes de ver la ficha. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**Caso: solicita el entorno correcto.** Supón que Ana mantiene una calculadora antigua de Windows y Bruno quiere iniciar una aplicación compatible con varios sistemas. Haz esta ficha de decisión en papel o en un editor de texto (es una ficha, no código).

| Persona | Necesidad | Qué investigar |
|---|---|---|
| Ana | Mantener una aplicación existente | Destino de .NET Framework en el proyecto y versión compatible instalada. |
| Bruno | Crear nueva aplicación multiplataforma | .NET moderno y bibliotecas compatibles con sus sistemas. |

Si ya tienes Visual Studio y un proyecto de práctica de .NET Framework, abre sus propiedades en el Explorador de soluciones. En la sección de aplicación busca «Marco de destino» o «Target framework», el nombre puede cambiar según el idioma de la interfaz. Solo lee ese valor; no lo cambies. Si no tienes proyecto, la ficha anterior basta: en el capítulo 02 crearemos uno.

Antes de mirar el resultado, intenta responder: ¿poder ejecutar una aplicación que usa .NET Framework 4.8 demuestra que puedes compilar un proyecto para 4.8? **No necesariamente.** El equipo podría tener el componente de ejecución, pero no las referencias de desarrollo. Y si encuentras «.NET 8», no lo interpretes como «.NET Framework 8».

Si falta una herramienta o el sistema no es Windows compatible, registra qué falta; no descargues ejecutables de páginas desconocidas ni reinstales componentes existentes por ensayo y error.


![El lenguaje, su compilación y el entorno de ejecución se conectan sin ser la misma cosa.](../assets/mapa-01.svg)


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Antes de mantener programas heredados o decidir una plataforma. Microsoft recomienda .NET moderno para desarrollos nuevos, aunque las aplicaciones existentes de .NET Framework pueden seguir mantenidas conforme a sus dependencias y sistemas compatibles.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Dibuja el camino de fuente C# a CLR; nombra biblioteca de clases y destino.

**Aceptación:** Entrega esquema con lenguaje, compilador, formato generado, CLR, biblioteca y destino distinguidos.

#### 2 · Intermedia — transferencia

Una biblioteca te entrega un gestor de préstamos escrito en C#, cuyo destino dice .NET Framework 4.8. El equipo B tiene un entorno para .NET moderno, pero no las referencias de desarrollo de Framework. Completa una ficha de cuatro líneas: lenguaje, destino, componente necesario para construir y por qué el destino de B no debe cambiarse sin estudiar compatibilidad. Separa los hechos de lo que todavía debes comprobar.

**Aceptación:** Redacta la ficha de cuatro elementos; señala requisitos confirmados y los que aún deben comprobarse sin cambiar destino.

#### 3 · Difícil — creación y diagnóstico

Dos equipos dicen «.NET», uno destino Framework 4.8 y otro .NET moderno; redacta decisión para mantener proyecto antiguo sin cambiar destino.

**Incidencia sin causa revelada:** Proyecto falla al construir aunque hay runtime. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Justifica qué runtime y referencias requiere el proyecto antiguo frente a moderno; identifica evidencia faltante de compilación sin prometer equivalencia.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dibuja recorrido para app C# cuyo destino dice Framework 4.8; indica dónde buscar referencias para construir y runtime para ejecutar.
- **7 días:** resuelve la recuperación de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1), indicando qué parte aplica a Lenguaje, compilador, biblioteca y CLR.
- **30 días:** completa la transferencia de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Actividad conceptual; no se ejecutó código.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Visión general de Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview) · [Paquetes de desarrollo](https://learn.microsoft.com/en-us/dotnet/framework/install/guide-for-developers).

[← Portada](../README.md)

**Siguiente:** [Siguiente · capítulo 02](02-crea-y-ejecuta-un-proyecto-framework.md) cuando hayas terminado las prácticas.
