# 01 · Distingue el lenguaje, la biblioteca y el CLR

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Crea y ejecuta un proyecto C# Framework

Imagina que recibes una aplicación de escritorio que un compañero dejó funcionando en Windows. Te dicen que está hecha en C#, pero eso no te explica todavía qué necesita para arrancar. C# es el idioma de sus instrucciones; .NET Framework aporta el entorno donde se ejecutan. Vamos a reconocer estas piezas antes de abrir un proyecto.

## Las piezas que vas a usar

- **Lenguaje:** conjunto de reglas con las que escribimos instrucciones. C# se pronuncia «C sharp»; no es una aplicación, ni un motor de datos.
- **Compilador:** revisa las instrucciones y las convierte en un formato intermedio (IL) que entiende el entorno. Si falta una regla del lenguaje, la compilación puede fallar sin producir un ejecutable nuevo.
- **CLR** (Common Language Runtime): entorno que administra la ejecución, la memoria y otras tareas. Convierte código intermedio a instrucciones nativas cuando corresponde.
- **Biblioteca de clases:** piezas reutilizables, por ejemplo, mostrar texto, manejar fechas o abrir archivos. Una clase agrupa datos y comportamientos.
- **Framework:** conjunto de estas herramientas y reglas de trabajo. .NET Framework está ligado a Windows; .NET moderno es otra familia de plataforma que admite varios sistemas. Los números 4.8 y 8 no representan dos ediciones equivalentes: uno corresponde a .NET Framework y el otro a .NET moderno.
- **Proyecto y destino:** proyecto es una carpeta con código y configuración; destino es la plataforma para la que se construye. El entorno integrado Visual Studio combina editor, compilador y herramientas de diagnóstico. El componente de ejecución permite abrir una aplicación existente, pero el paquete de desarrollo incluye referencias necesarias para construirla.

![El lenguaje, su compilación y el entorno de ejecución se conectan sin ser la misma cosa.](../assets/mapa-01.svg)

### ¿Por qué?

Saber escribir C# no basta para abrir cualquier programa escrito en C#. Debes conocer qué biblioteca, versión y sistema operativo espera.

### ¿Para qué?

Para elegir herramientas y evitar tratar una aplicación que apunta a .NET Framework como si fuera una aplicación moderna.

### ¿Cómo?

**Caso: solicita el entorno correcto.** Supón que Ana mantiene una calculadora antigua de Windows y Bruno quiere iniciar una aplicación compatible con varios sistemas. Haz esta ficha de decisión en papel o en un editor de texto (es una ficha, no código).

| Persona | Necesidad | Qué investigar |
|---|---|---|
| Ana | Mantener una aplicación existente | Destino de .NET Framework en el proyecto y versión compatible instalada. |
| Bruno | Crear nueva aplicación multiplataforma | .NET moderno y bibliotecas compatibles con sus sistemas. |

Si ya tienes Visual Studio y un proyecto de práctica de .NET Framework, abre sus propiedades en el Explorador de soluciones. En la sección de aplicación busca «Marco de destino» o «Target framework», el nombre puede cambiar según el idioma de la interfaz. Solo lee ese valor; no lo cambies. Si no tienes proyecto, la ficha anterior basta: en el capítulo 02 crearemos uno.

Antes de mirar el resultado, intenta responder: ¿poder ejecutar una aplicación que usa .NET Framework 4.8 demuestra que puedes compilar un proyecto para 4.8? **No necesariamente.** El equipo podría tener el componente de ejecución, pero no las referencias de desarrollo. Y si encuentras «.NET 8», no lo interpretes como «.NET Framework 8».

Si falta una herramienta o el sistema no es Windows compatible, registra qué falta; no descargues ejecutables de páginas desconocidas ni reinstales componentes existentes por ensayo y error.

### ¿Cuándo usarlo?

Antes de mantener programas heredados o decidir una plataforma. Microsoft recomienda .NET moderno para desarrollos nuevos, aunque las aplicaciones existentes de .NET Framework pueden seguir mantenidas conforme a sus dependencias y sistemas compatibles.

### Práctica

Una biblioteca te entrega un gestor de préstamos escrito en C#, cuyo destino dice .NET Framework 4.8. El equipo B tiene un entorno para .NET moderno, pero no las referencias de desarrollo de Framework. Completa una ficha de cuatro líneas: lenguaje, destino, componente necesario para construir y por qué el destino de B no debe cambiarse sin estudiar compatibilidad. Separa los hechos de lo que todavía debes comprobar.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Verificación:** revisión documental con referencias oficiales. Actividad conceptual; no se ejecutó código.

Fuentes: [Visión general de Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview) · [Paquetes de desarrollo](https://learn.microsoft.com/en-us/dotnet/framework/install/guide-for-developers).

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Crea y ejecuta un proyecto C# Framework
