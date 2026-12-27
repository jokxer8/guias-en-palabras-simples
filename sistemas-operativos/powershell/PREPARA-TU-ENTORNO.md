# Preparación · PowerShell desde cero

[Portada](README.md) · [Primer capítulo](capitulos/README.md)

Una consola recibe texto. PowerShell devuelve objetos con propiedades. Aprenderás a consultar, filtrar y documentar datos sin tocar los originales.

## Modalidades de estudio

**Lectura, sin instalaciones:** Ficha de a.txt vacío, b.txt de dos bytes: predice nombre, tamaño y qué cambia si solo muestras nombre.

**Laboratorio, solo si ya dispones del entorno autorizado:** PowerShell 7 ya disponible y carpeta propia de prueba. Localiza pwsh, consulta $PSVersionTable.PSVersion y distingue Windows PowerShell 5.1. Abre una terminal de PowerShell 7 (en Windows busca PowerShell 7 en Inicio, o selecciona pwsh si ya está disponible). El indicador muestra dónde puedes escribir órdenes; no lo copies. Una carpeta de prueba es distinta de la unidad donde conservas tus documentos. Abre el explorador de archivos, crea una carpeta nueva y copia únicamente archivos ficticios. Si abres PowerShell desde esa carpeta, confirma su ubicación con `Get-Location`: esta orden no cambia archivos ni la carpeta. Si estás en otra carpeta, abre la consola desde la carpeta nueva o escribe `Set-Location -LiteralPath 'ruta-de-tu-carpeta'`, sustituyendo el texto entre comillas por la ruta que aparece en el explorador. Set-Location cambia la carpeta actual de la consola, no los archivos; -LiteralPath toma la ruta exacta. Las comillas preservan espacios.

Para la primera práctica hay tres [archivos de preparación](practicas/datos/01/README.md) listos con tamaños comprobables. Evita depender de la codificación o del salto de línea de un editor. No precisas aprender a crear archivos con comandos para estudiar cómo se consultan.

No modifiques perfiles, políticas ni permisos. Si no tienes la consola, conserva lectura y marca ejecución pendiente.

Consulta [documentación oficial](https://learn.microsoft.com/es-es/powershell/scripting/overview). Las predicciones son evidencia conceptual, no prueba de ejecución.
