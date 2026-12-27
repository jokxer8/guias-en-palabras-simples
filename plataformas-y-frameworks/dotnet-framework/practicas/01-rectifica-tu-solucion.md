# 01 · Rectifica tu solución

[← Capítulo](../capitulos/01-distingue-lenguaje-biblioteca-y-clr.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

C# es lenguaje, compilación produce ensamblado IL, CLR ejecuta; biblioteca ofrece API.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

- Lenguaje: C#.
- Destino: .NET Framework 4.8.
- Falta comprobar el paquete de referencias de desarrollo 4.8 y compatibilidad de Windows.
- El equipo B no debe cambiar el destino: tener .NET moderno no demuestra compatibilidad con Framework. No se conoce el estado de ejecución de B.

</details>

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

Comprobar targeting pack/referencias 4.8 y runtime instalado, no asumir equivalencia ni migrar.

**Diagnóstico orientativo:** Proyecto falla al construir aunque hay runtime: diferencia referencias de desarrollo de runtime.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
