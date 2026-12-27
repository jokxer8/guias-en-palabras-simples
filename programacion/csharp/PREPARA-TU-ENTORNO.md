# Prepara tu entorno de C# desde cero

[Portada](README.md) · [Primera lección](capitulos/01-crea-y-ejecuta-una-aplicacion-de-consola.md)

Necesitas un editor para guardar código, un SDK de .NET para construirlo y una terminal para pedir al SDK que lo ejecute. El runtime permite ejecutar aplicaciones, pero no basta para crear un proyecto. No necesitas Visual Studio completo ni una licencia comercial.

- Si todavía no dispones del SDK, lee la ruta conceptual: predice qué mensajes aparecerían, explica las instrucciones y registra ejecución pendiente. No declares que has ejecutado el programa.
- Si cuentas con una computadora autorizada, abre una terminal y ejecuta `dotnet --list-sdks`. El resultado debe incluir un SDK .NET 8 o posterior para los ejemplos; consulta la [instalación oficial](https://dotnet.microsoft.com/download) según tu sistema y conserva la versión compatible. No instales en un equipo que no administras sin permiso.
- Desde una carpeta vacía de práctica ejecuta `dotnet new console -o Taller`. La opción `-o` fija la carpeta. Entra en ella desde el explorador o con `cd Taller`. Abre Program.cs: aquí se escribe el código; Taller.csproj indica qué proyecto construye .NET.
- Guarda `Console.WriteLine("Primera prueba");` en Program.cs. En la terminal situada en Taller ejecuta `dotnet run`. Debe aparecer exactamente Primera prueba. Si aún muestra el mensaje generado, verifica el archivo, guardado y carpeta, no reinstales.
- Trabaja con copias, nunca con material real o archivos de otros proyectos. El primer capítulo retoma estos pasos y explica los símbolos.

**Listo para avanzar:** distingues código de comando de terminal y puedes anticipar o comprobar dónde aparecerá el mensaje.
