# 12 · Distingue proveedores y mapeos avanzados

[← Capítulo 11 ](11-genera-modelos-desde-una-base-y-usa-tipos-complejos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Mide rendimiento y prueba reglas

Un equipo evalúa abrir un catálogo de práctica en SQLite y otro en PostgreSQL. Ver una cadena de conexión conocida no significa que el modelo EF6 pueda funcionar sin más: el proveedor tiene que entender el contrato EF6.

### Antes de continuar

**Requisitos:** EF6 de capítulos 01/04/11, ADO.NET de [Framework 10](../../dotnet-framework/capitulos/10-consulta-datos-con-ado-net-parametrizado.md). Actividad de lectura: ninguna instalación, conexión, credencial ni motor necesarios.

**Recupera sin mirar:** Qué diferencia hay entre esquema físico y modelo, y por qué una clase no demuestra compatibilidad del proveedor?

## Las piezas que vas a usar

- El proveedor ADO.NET conecta .NET a un motor. EF6 necesita adicionalmente servicios específicos que traduzcan el modelo, las consultas y comandos al motor (DbProviderServices). Una cadena de conexión indica destino y opciones, no implementa esa traducción.
- EF6 usa System.Data.Entity; EF Core usa Microsoft.EntityFrameworkCore. Paquetes cuyo nombre contiene SQLite o Npgsql no bastan para verificar la familia. Comprueba en documentación oficial: familia EF6 explícita, versión del paquete, destino .NET, dependencias, arquitectura y funciones requeridas. Un listado de proveedores no certifica nivel de soporte.
- Para PostgreSQL, Npgsql documenta un proveedor EF6 legado no mantenido activamente; distinguir Npgsql ADO.NET y su proveedor EF Core. Para SQLite, Microsoft lista proveedores de terceros para EF6; System.Data.SQLite ha distribuido System.Data.SQLite.EF6, distinto de Microsoft.EntityFrameworkCore.Sqlite. La existencia histórica no asegura compatibilidad actual ni migraciones. No se recomienda cambiar producción o instalar ese legado a ciegas.
- Un mapeo avanzado puede dividir una entidad entre tablas con una clave compartida (*entity splitting*) o usar nombres diferentes para columnas. T4 es una plantilla para generar archivos, no un motor. En EDMX el código generado puede sobrescribirse; conserva extensiones separadas, revisa diferencias y no edites una base real. Estos son panoramas de lectura, no se exige escribir sintaxis avanzada.

## Del ejemplo a una hipótesis

**Predice primero:** Ficha ficticia A: solo ADO.NET, Framework 4.8; B: EF Core, .NET 8; C: EF6, Framework 4.8, lectura confirmada por fabricante, migraciones no declaradas. Para un sistema legado EF6/4.8 que necesita leer y migrar, qué candidatos pasan familia y destino, y cuál puede declararse completamente validado?

<details>
<summary>Ejemplo guiado: observar, contrastar y modificar</summary>

~~~text
FICHA DE DECISIÓN (datos ficticios)
Requisito: EF6, Framework 4.8, lectura y migraciones
A: ADO.NET | 4.8 | lectura ADO.NET
B: EF Core | .NET 8 | lectura y migraciones EF Core
C: EF6 | 4.8 | lectura documentada | migraciones sin evidencia
~~~

A no documenta servicios EF6; B corresponde a otro ORM; C supera familia/destino pero falta prueba de migraciones y compatibilidad real. Ninguno puede declararse validado. Si el requisito se reduce a lectura, C pasa una revisión documental parcial, no una ejecución. En un laboratorio autorizado el orden sería registrar versiones, preparar copia desechable, consulta por clave (incluido Id inexistente), verificar filas, comparar esquema antes y después y solo probar migraciones en una copia independiente si se confirma soporte. Si se recibe un error «provider not registered», verifica familia y configuración sin sustituir DLL aleatoriamente. No se ejecutó ningún motor ni paquete.

</details>

![Motor y ADO.NET → Servicios EF6 → Prueba por versión](../assets/mapa-12.svg)

### Cuándo usarlo

Al mantener o evaluar portabilidad de una aplicación EF6. No prometas equivalencia automática de funciones SQL, tipos, migraciones ni transacciones. Para un proyecto nuevo compara alternativas modernas siguiendo requisitos, no abandones legado sin plan.

### Prácticas independientes

Resuelve cada reto desde sus propios datos. Entrega código o traza razonada según entorno; distingue hipótesis de ejecución.

#### 1 · Fácil — Descarta nombres parecidos

Aplicación EF6/4.8 para lectura SQLite. Ficha P: ADO.NET SQLite, 4.8, sin servicios EF6. Q: Microsoft.EntityFrameworkCore.Sqlite, .NET 8. R: proveedor EF6/4.8, lectura documentada, versión no comprobada. Clasifica los tres y entrega justificación.

**Aceptación:** P y Q descartados, R revisión provisional, nada como ejecutado.

#### 2 · Intermedia — Requisito cambia

Proveedor ficticio PostgreSQL S documenta EF6/4.8, lectura y parámetros; no declara migraciones. Proyecto requiere leer y migrar. Decide ahora y si se quita requisito de migración; incluye prueba de Id 21 existente y 99 ausente (copia con filas Id21,22).

**Aceptación:** Distingue evidencia documental y real; no confundir ninguna fila con cero.

#### 3 · Difícil — Mapeo y regeneración

Entidad Cliente Id 9 aparece en tabla Cliente(Id=9,Nombre=A) y ClienteDetalle(Id=9,Nota=B). Id10 aparece solo en Cliente; la regla del mapeo exige fila de detalle para cada cliente. Dibuja mapeo que divide una entidad con clave compartida y detecta defecto; define qué conservar si regeneras T4.

**Aceptación:** Identifica desajuste Id10 y no cuenta detalle como entidad independiente; protege fuentes originales.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 aún no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Registra aparte entorno y repetición.

- **24 h:** Ficha EF Core para SQLite y ficha EF6 para SQLite: decide cuál investigar en legado EF6.
- **7 días:** Para proveedor EF6 de PostgreSQL con lectura pero sin migraciones comprobadas, decide si puede alterar esquema.
- **30 días:** Modelo dividido: tabla principal Id 2,3 y detalle Id 2,4; requisito correspondencia uno a uno. Identifica dos discrepancias.

[Rectifica después de intentar](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-12).

El repaso acumulativo del módulo se inicia al concluir sus capítulos y evaluación, no hoy.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución del entorno específico y aprendizaje observado pendientes.

Fuentes: [Proveedores EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/providers/) · [Modelo de proveedor EF6](https://learn.microsoft.com/en-us/ef/ef6/fundamentals/providers/provider-model) · [Npgsql EF6 legado](https://www.npgsql.org/ef6/) · [Npgsql](https://www.npgsql.org/) · [FAQ histórica de System.Data.SQLite y su paquete EF6](https://system.data.sqlite.org/home/doc/45f0cee292148b69/www/faq.wiki) · [Mapeo de tipos EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/code-first/fluent/types-and-properties) · [Comparación EF6/EF Core](https://learn.microsoft.com/en-us/ef/efcore-and-ef6/).

[← Capítulo 11 ](11-genera-modelos-desde-una-base-y-usa-tipos-complejos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Mide rendimiento y prueba reglas
