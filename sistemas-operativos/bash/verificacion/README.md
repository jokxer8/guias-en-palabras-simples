# Comprobaciones técnicas · Bash 3.1

[Volver a la guía](../README.md) · [Evaluaciones acumulativas](../EVALUACIONES-ACUMULATIVAS.md)

Verificación del 27 de diciembre de 2026 en un entorno Linux aislado, GNU Bash 5.2.37. El verificador lee bloques bash directamente de los capítulos 03–10 y las rectificaciones 12–13. Comprueba 26 resultados, incluyendo cinco implementaciones incorrectas detectadas (sin comillas, sin ancla, aceptar directorio, omitir última fila y omitir base decimal).

Se comprueban estados 0/1/2/3, salidas y avisos, nombres con espacios, caso de directorio con extensión .txt, ficha vacía, repetición y conservación de los archivos propios. Para los módulos 01 y 02 se reproducen solo los datos de sus evaluaciones; no se presentan como extracción automática del ejemplo publicado. El módulo 04 usa el informe real del capítulo 10 con los datos de la evaluación.

Para reproducir desde esta carpeta, con Bash y Python 3 ya disponibles:

    python3 -B verificar-3.1.py

El script utiliza directorios temporales nuevos y no instala herramientas, no usa privilegios ni accede a datos personales. El verificador comprueba casos definidos; no acredita todas las variantes de las prácticas ni competencia del lector. La ejecución en otros entornos y la validación pedagógica con participantes quedan pendientes.
