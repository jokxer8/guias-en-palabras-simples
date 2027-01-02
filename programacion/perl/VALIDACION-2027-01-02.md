# Validación técnica · Perl 01–02 · 2 de enero de 2027

[← Plan Maestro](PLAN-MAESTRO.md) · [Matriz](MATRIZ-CONOCIMIENTOS.md)

**Editorial/documental:** los capítulos 01–02, sus seis retos y el primer módulo se contrastaron con Perldoc y el índice GoalKicker. Se resolvieron los datos del enunciado antes de cotejar la clave. No se ha evaluado a estudiantes.

**Técnica:** Perl 5.40.1, Linux x86_64, 39 ejecuciones locales de scripts dentro de directorios temporales aislados, sin instalaciones ni acceso a equipo personal, con estado 0 y stderr vacío. Reproduce: desde esta carpeta, `python3 practicas/verificar_01_02.py` (Python es herramienta de verificación del autor, no requisito del estudiante). Se extrae el bloque literal de los archivos Markdown, no una reescritura. Se prueban originales, cambios controlados y restauraciones.

<details><summary>Evidencia del autor: resultados, consultar solo después del intento</summary>

    OK 'Paquete recibido\nMesa 4\n'
    OK 'Paquete recibidoMesa 4\n'
    OK 'Paquete recibido\nMesa 4\n'
    OK 'Total: 22\n'
    OK 'Total: 14\n'
    OK 'Total: 9\n'
    OK 'Total: 22\n'
    OK 'Total: -2\n'
    OK 'Total: $total'
    OK 'Fila 8\n'
    OK 'Puerta abierta\nZona 2\n'
    OK 'Prestamo\nEntrega\n'
    OK 'Puerta abiertaZona 2\n'
    OK 'Entrega\nPrestamo\n'
    OK 'Costo: 28\n'
    OK 'Por grupo: 9\n'
    OK 'Saldo: 28\n'
    OK 'Costo: 0\n'
    OK 'Por grupo: 6\n'
    OK 'Saldo: 0\n'
    OK 'Orden 6\nTotal: 23\n'
    OK 'Orden 6\nTotal: 12\n'
    OK 'Orden 6\nTotal: 23\n'
    OK 'Orden 6\nTotal: 3\n'
    OK 'Orden 6\nTotal: 7\n'
    OK 'Orden 6\nTotal: 3\n'
    OK 'Orden 6\nTotal: 11\n'
    OK 'Orden 6\nTotal: 9\n'
    OK 'Orden 6\nTotal: 11\n'
    OK 'Por grupo: 31.5\n'
    OK 'Por grupo: 9\n'
    OK 'Orden 6\nTotal: $total'
    OK 'Orden 6\nTotal: 23\n'
    OK 'Orden 6\nTotal: $total'
    OK 'Orden 6\nTotal: 3\n'
    OK 'Orden 6\nTotal: $total'
    OK 'Orden 6\nTotal: 11\n'
    OK 'Orden 6Total: 23\n'
    OK 'Orden 6\nTotal: 23\n'

</details>

| Capacidad | Defecto discriminado | Verificación |
|---|---|---|
| Mensajes separados y orden | Omitir un salto o invertir las instrucciones | Comparación literal de stdout en 01 y práctica de biblioteca |
| Calcular un costo | Sumar precio y cantidad en lugar de multiplicar | Cambio de operador, datos normales y cero |
| Agrupar operaciones | Omitir paréntesis antes de repartir | Compara resultados distintos, luego restaura |
| Interpolar el valor | Usar comillas simples y mostrar el nombre literal | Contraste en ejemplo y en tres casos de evaluación |
| Integrar el cargo fijo | Sumar todos los valores y perder multiplicación | Tres casos de evaluación, original, mutante y restaurado |

**Límites:** no se ejecutaron casos en Windows, macOS, otros intérpretes/versiones ni un piloto con personas; tampoco se probó cada variante de repaso. No se acredita dominio profesional. El diagnóstico del archivo no guardado se revisó documentalmente.

**Presentación:** tres SVG originales renderizados localmente con Inkscape a 380 px de ancho, inspección visual de la portada y los dos mapas sin cortes de texto. Vista real GitHub y prueba de lectura con estudiantes no confirmadas.
