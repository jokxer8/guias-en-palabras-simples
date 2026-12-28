# 09 · Rectifica tu solución

[← Capítulo](../capitulos/09-enumeraciones-y-guardas.md) · [Capítulos](../capitulos/README.md)

Consulta después de tu intento. Resultados previstos; la validación del entorno tiene su registro separado.

<details><summary>Reto Fácil · Respuesta y razonamiento</summary>

~~~typescript
enum Luz { Rojo="rojo", Verde="verde", Amarillo="amarillo" }
function indicar(luz:Luz):string {
    if (luz === Luz.Verde) { return "pase"; }
    if (luz === Luz.Rojo) { return "deténgase"; }
    return "prepare";
}
console.log(indicar(Luz.Verde));
console.log(indicar(Luz.Rojo));
console.log(indicar(Luz.Amarillo));
~~~
Resultados pase, deténgase, prepare. `indicar("violeta")` requiere diagnóstico separado de tsc. Si devuelves deténgase para cualquier opción no verde, Amarillo lo detecta. Repite cambiando la instrucción de Amarillo sin alterar Rojo.

</details>

<details><summary>Reto Intermedia · Respuesta y razonamiento</summary>

~~~typescript
enum Nivel { Bajo="bajo", Medio="medio", Alto="alto" }
function decidir(nivel:Nivel|null):string {
    if(nivel === null) { return "sin lectura"; }
    if(nivel === Nivel.Bajo) { return "pedir"; }
    return "esperar";
}
console.log(decidir(Nivel.Bajo));
console.log(decidir(Nivel.Medio));
console.log(decidir(Nivel.Alto));
console.log(decidir(null));
~~~
Resultados pedir, esperar, esperar, sin lectura. Clasificar null como Bajo falla el cuarto caso. Otra solución válida usa decisiones anidadas, siempre que conserve los cuatro resultados. Repite con la regla que avisa para Bajo y Medio y distingue ausencia.

</details>

<details><summary>Reto Difícil · Respuesta y razonamiento</summary>

~~~typescript
enum Modo { Paro="paro", Marcha="marcha", Pausa="pausa" }
function validar(dato:string|null):string {
    if(dato === null) { return "sin dato"; }
    if(dato === Modo.Paro || dato === Modo.Marcha || dato === Modo.Pausa) {
        return dato;
    }
    return "rechazado";
}
console.log(validar("paro"));
console.log(validar("marcha"));
console.log(validar("pausa"));
console.log(validar("desconocido"));
console.log(validar(""));
console.log(validar(null));
~~~
Resultados paro, marcha, pausa, rechazado, rechazado, sin dato. Permitir cualquier texto no vacío admitiría desconocido; omitir pausa falla ese miembro. Se puede utilizar una comparación por rama y conservar las seis decisiones. Repite con "PAUSA", "pausa", null; no cambies las mayúsculas automáticamente sin una regla que lo autorice.

</details>

**Un intento nuevo sin consultar:** Define enum Acceso con Abierto y Cerrado; clasifica ambos y null. Anota evidencia y grado de ayuda.

<details><summary>Rectifica los repasos de 24 h, 7 y 30 días después de intentarlos</summary>

24 h: Abierto→abierto, Cerrado→cerrado, null→sin registro. 7 días: Prestado→vigente, Vencido→aviso, Devuelto→cerrado, null→sin registro. 30 días: sí→sí, no→no, tal vez y cadena vacía→rechazado, null→sin dato. Compara pertenencia exacta; no confundas contenido con validez.

</details>
