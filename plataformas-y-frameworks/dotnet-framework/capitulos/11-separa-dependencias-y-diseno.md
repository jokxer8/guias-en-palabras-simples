# 11 · Separa dependencias y diseño

[← Capítulo 10 ](10-consulta-datos-con-ado-net-parametrizado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 12](12-diagnostica-errores-y-prueba-reglas.md)

Una cooperativa calcula el costo de bolsas. Hoy el precio llega de una tabla local, mañana de una consulta. La regla de total no debe cambiar cuando cambia la procedencia del precio.

### Antes de continuar

**Requisitos:** Recuerda clases y variables de 02, referencias de 05 y consulta de 10. Windows con proyecto de consola Framework 4.8 ya preparado, sin paquetes. La lectura conceptual es suficiente para comenzar.

**Recupera sin mirar:** Si la consulta de 10 cambia el mínimo, cambia también el texto fijo? Distingue dato de procedimiento.

## Las piezas que vas a usar

- Una **dependencia** es algo que una clase necesita para cumplir su trabajo. Una interfaz (*interface*) declara el contrato; aquí exige un método que devuelva un precio entero. No contiene la regla de cálculo. Una clase que la implementa usa `:` después de su nombre.
- Un constructor tiene el nombre de la clase y recibe los objetos que necesita al crearse; no se declara un tipo de retorno. `private readonly` limita el acceso al campo y evita reasignarlo fuera de la declaración o constructor. En el constructor `precio = origen;` guarda la referencia recibida. Las llaves delimitan cada bloque; `return` proporciona el valor y termina el método.
- `new` crea una instancia; la composición se realiza desde Main, donde se elige qué objeto entregar. Esta es inyección manual de dependencias; no necesitas contenedores, servicios externos ni paquetes NuGet. `int` almacena enteros, `*` multiplica. Los precios son pesos enteros pequeños y las cantidades no negativas; no se enseña aritmética monetaria de producción.

## Del ejemplo a una hipótesis

**Predice primero:** Con cantidad 3, predice los dos resultados si cambias solo el objeto proveedor de precio, de 4 a 7. Qué parte no debería modificarse?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

~~~csharp
using System;

interface IPrecio
{
    int Obtener();
}
class PrecioFijo : IPrecio
{
    private readonly int valor;
    public PrecioFijo(int p) { valor = p; }
    public int Obtener() { return valor; }
}
class Pedido
{
    private readonly IPrecio precio;
    public Pedido(IPrecio origen) { precio = origen; }
    public int Total(int cantidad) { return cantidad * precio.Obtener(); }
}
class Program
{
    static void Main()
    {
        var a = new Pedido(new PrecioFijo(4));
        var b = new Pedido(new PrecioFijo(7));
        Console.WriteLine(a.Total(3));
        Console.WriteLine(b.Total(3));
    }
}
~~~

El resultado previsto es 12 y 21. Lee las clases por orden: primero contrato, luego proveedor, después regla y por último composición. Si solo se prueba el proveedor de 4, una regla que multiplica por 4 sin consultar el contrato parece correcta. Sustituye el proveedor por 7 y luego restaura el original: esa comparación encuentra el acoplamiento. Si el compilador informa que PrecioFijo no implementa Obtener, coteja nombre y retorno del contrato; corrige y recompila. No se ha compilado este programa en Windows; realiza la traza si no hay entorno.

</details>

![Contrato IPrecio → Proveedor elegido → Pedido calcula](../assets/mapa-11.svg)

### Cuándo usarlo

Cuando se necesita probar una regla con datos controlados o cambiar origen de datos. No añadas interfaces solo para envolver variables triviales; se justifican cuando la separación permite sustituir responsabilidades. Un proveedor real que use conexión ADO.NET necesita probarse aparte.

### Prácticas independientes

Resuelve cada reto desde sus propios datos. Entrega código o traza razonada según entorno; distingue hipótesis de ejecución.

#### 1 · Fácil — Dos proveedores

Crea dos pedidos con proveedores 2 y 9 y cantidad 5. No cambies Total. Entrega código de composición o traza con las dos salidas y explica qué permanece idéntico.

**Aceptación:** Distingue ambas salidas y mantiene un método Total.

#### 2 · Intermedia — Proveedor sin costo

Sin tocar Pedido, modela un proveedor de precio 0 y otro 6, cantidad 4. Entrega salidas y explica por qué un cero no es un proveedor ausente.

**Aceptación:** Ambos casos conservan contrato y regla; el cero no se sustituye.

#### 3 · Difícil — Origen alternativo

Define una clase PrecioPromocion que implemente IPrecio y devuelva 3, sin cambiar Pedido. Compárala con PrecioFijo(5), cantidades 1 y 4. Entrega contrato/implementación o esquema, cuatro salidas y explicación del error si se crean dependencias dentro de Total.

**Aceptación:** Dos implementaciones, cuatro casos correctos, decisión justificada.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Con proveedor 8 y cantidad 2, y luego proveedor 5 con la misma cantidad, traza ambos totales.
- **7 días:** Para proveedores 0 y 3, cantidad 6, decide si la regla ignora el cero y explica cómo detectarlo.
- **30 días:** Una regla de envío usa proveedor 4 aunque se le entrega 9; cantidad 2. Explica dónde revisar y prueba otros proveedores 1 y 7.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).

El repaso acumulativo del módulo se inicia al concluir sus capítulos y evaluación, no hoy.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Inyección de dependencias, principios generales](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection-guidelines) (la biblioteca moderna no se usa aquí).

[← Capítulo 10 ](10-consulta-datos-con-ado-net-parametrizado.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 12](12-diagnostica-errores-y-prueba-reglas.md)
