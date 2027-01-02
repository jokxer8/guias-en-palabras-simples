# Prepara tu entorno de Rails

[← Portada](README.md) · [Capítulos](capitulos/README.md)

## Un recorrido sin instalación

Necesitas papel o un editor de texto para las tarjetas. La terminal es la ventana que recibe comandos de texto; el editor conserva los archivos; el navegador consulta las páginas. Registra resultados previstos como tales si no ejecutas.

## Laboratorio opcional ya preparado

La [guía oficial de inicio](https://guides.rubyonrails.org/getting_started.html) para Rails 8.1 establece Ruby >= 3.2, Rails 8.1 y editor. Verifica además las versiones y compatibilidad del entorno concreto. Una gem es un paquete Ruby, Bundler administra dependencias. No gastes ni uses una instalación antigua por seguir el libro histórico. La [guía de instalación oficial](https://guides.rubyonrails.org/install_ruby_on_rails.html) orienta al lector que decida preparar un laboratorio aparte; no forma parte de las tareas obligatorias.

Usa un proyecto descartable llamado cartel_prueba, generado con Rails 8.1 y bases SQLite locales descartables de desarrollo/prueba. Nunca reutilices un proyecto privado ni conectes su base real. Solo genera un proyecto con rails new si autorizaste expresamente la preparación de ese laboratorio y sus dependencias; de lo contrario utiliza tarjetas. Confirma la configuración de conexión antes de ejecutar db:prepare. No compartas Gemfile.lock ni registros si provienen de un proyecto ajeno.

No publiques ni abras puertos, usa 127.0.0.1; detén el servidor de práctica con Ctrl+C en su terminal. Si no tienes las herramientas, la ruta conceptual es suficiente para las primeras actividades. La ejecución del framework se valida aparte.
