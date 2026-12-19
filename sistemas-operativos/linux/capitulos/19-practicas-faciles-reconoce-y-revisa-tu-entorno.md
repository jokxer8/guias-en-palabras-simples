# 19 · Prácticas fáciles: reconoce y revisa tu entorno

[Anterior](18-documenta-y-comprueba-la-recuperacion.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md)

## Antes de seguir

Piensa en una ficha con tres espacios para cada consulta: **pregunta**, **resultado** y **límite**. Por ejemplo, si no puedes leer el diario, sabes que la consulta no produjo evidencia; no sabes aún si hubo fallos. Usa esa distinción para elegir herramientas conocidas sin mirar las soluciones.

Te prestan una máquina virtual de práctica. Antes de instalar o tocar algo, necesitas describir qué hay y separar las observaciones de las conclusiones.

## ¿Por qué?

Un archivo ausente o una consulta sin permisos no significa que el sistema esté roto.

## ¿Para qué?

Identificar la distribución, los permisos, el espacio, los procesos, la red y la disponibilidad de registros.

## ¿Cómo?

En una VM propia, usa consultas de lectura y registra qué viste y qué no pudiste ver.

![A: Identifica; B: Observa; C: Anota límites](../assets/19-esquema.svg)

### 1. Identifica el entorno

Anota nombre de la distribución, usuario y si dos herramientas (`bash`, `ip`) están disponibles.

**Cómo sabes que lo lograste:** Distingue distribución de versión del núcleo y comando ausente de paquete no instalado.

### 2. Compara archivo, proceso y espacio

Crea un archivo propio en una carpeta temporal. Anota su permiso, un proceso visible de la sesión y el espacio libre del sistema de archivos que lo contiene.

**Cómo sabes que lo lograste:** Tres observaciones separadas: permisos, proceso y capacidad.

### 3. Lee red y registros sin cambiarlos

Lista interfaces y trata de leer tres entradas de tu registro de usuario si el entorno lo permite. No compartas direcciones ni registros completos.

**Cómo sabes que lo lograste:** Si no hay herramientas, permisos o entradas, lo anotas sin declarar un fallo.

## ¿Cuándo usarlo?

Al empezar un laboratorio o cuando otra persona necesita repetir un diagnóstico.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](19-practicas-faciles-reconoce-y-revisa-tu-entorno-pistas.md) si te atoras y [Rectifica tu solución](19-practicas-faciles-reconoce-y-revisa-tu-entorno-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Una instantánea es un registro del estado de la VM; este recorrido no necesita cambios persistentes.

[Referencia técnica oficial](https://www.freedesktop.org/software/systemd/man/latest/os-release.html).
