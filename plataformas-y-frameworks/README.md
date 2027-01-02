# Plataformas y frameworks

![Reconoce plataforma → Modela el problema → Comprueba la ejecución](assets/mapa-de-la-categoria.svg)

[← Catálogo de guías](../README.md) · [Plan Maestro general](../PLAN-MAESTRO.md)

**2 guías completas editorialmente y 3 en desarrollo · 61 capítulos publicados.**

## El lenguaje no es toda la aplicación

C# y Visual Basic .NET expresan las instrucciones; una plataforma aporta el entorno de ejecución y bibliotecas. Una herramienta de acceso a datos como Entity Framework 6 ayuda a traducir operaciones con objetos a operaciones sobre una base de datos. Angular organiza la interfaz en el navegador; Ruby on Rails organiza cómo el servidor recibe peticiones, ejecuta reglas y devuelve respuestas. No son rutas intercambiables.

| Guía | Elígela si quieres… |
|---|---|
| [.NET Framework](dotnet-framework/README.md) | comprender y mantener aplicaciones de Windows que utilizan el Framework clásico, diferente de .NET moderno. |
| [Entity Framework 6](entity-framework/README.md) | modelar entidades y consultas con EF6, no con EF Core. |
| [Angular](angular/README.md) | construir una interfaz web moderna, por componentes, con TypeScript. |
| [AngularJS](angularjs/README.md) | leer, mantener y migrar una interfaz heredada, sin iniciar producción con software sin soporte. |
| [Ruby on Rails](ruby-on-rails/README.md) | construir una aplicación web de servidor con Ruby, rutas, controladores, modelos y vistas. |

[Plan Maestro de .NET Framework](dotnet-framework/PLAN-MAESTRO.md) · [Plan Maestro de EF6](entity-framework/PLAN-MAESTRO.md) · [Plan Maestro de Angular](angular/PLAN-MAESTRO.md) · [Plan Maestro de AngularJS](angularjs/PLAN-MAESTRO.md) · [Plan Maestro de Rails](ruby-on-rails/PLAN-MAESTRO.md)

## Pruébalo antes de elegir

Imagina una aplicación que registra productos. Separa tres cosas: las instrucciones que validan el nombre, el entorno que ejecuta esas instrucciones y la herramienta que guarda el producto en una base. Identifica qué guía explica cada parte. Ahora imagina que necesitas mostrar el producto en una página del navegador: distingue una interfaz moderna de una aplicación heredada antes de elegir su ruta. No necesitas una base real para comenzar.
