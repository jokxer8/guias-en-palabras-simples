# 20 · Prácticas intermedias: prepara una carpeta compartida y recupera sus datos

[Anterior](19-practicas-faciles-reconoce-y-revisa-tu-entorno.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](21-practicas-dificiles-recupera-un-servicio-de-laboratorio.md)

## Antes de seguir

Traza tres columnas: **quién puede entrar**, **qué se guardó** y **qué se recuperó**. Los permisos son reglas de acceso; el temporizador solo programa la tarea; restaurar implica poder leer un contenido recuperado en otro lugar. Decide qué mostrarías en cada columna antes de ir a la VM.

Quieres que otra cuenta lea una entrega del laboratorio, pero no que la modifique. Además necesitas demostrar que puedes recuperarla desde una copia.

## ¿Por qué?

Un directorio abierto de más expone archivos; una copia que nunca abriste puede no servir.

## ¿Para qué?

Separar lectura de escritura, programar una copia y recuperar un archivo en un destino distinto.

## ¿Cómo?

Usa una VM propia con instantánea, dos cuentas desechables y un grupo de práctica ya configurado; no modifiques servicios reales.

![A: Lectura acotada; B: Copia por horario; C: Restauración aparte](../assets/20-esquema.svg)

### 1. Comprueba los dos roles

Con una carpeta de laboratorio y un grupo compartido, deja que la segunda cuenta lea, pero no cree ni modifique archivos.

**Cómo sabes que lo lograste:** El propietario edita; la segunda cuenta puede leer y no escribir.

### 2. Programa una copia

Desde la cuenta propietaria programa una ejecución en unos minutos; haz que guarde el archivo en un directorio privado de práctica.

**Cómo sabes que lo lograste:** Distingue temporizador activo de ejecución confirmada por su registro y su archivo.

### 3. Recupera sin tocar el original

Extrae la copia en un directorio distinto. Compara el contenido con el original y registra coincidencia.

**Cómo sabes que lo lograste:** El archivo restaurado coincide y el original sigue intacto.

## ¿Cuándo usarlo?

Cuando quieras verificar los permisos y la recuperación sin usar datos de producción.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos-pistas.md) si te atoras y [Rectifica tu solución](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

No marques «automático» si solo ejecutaste el servicio a mano. Si la VM no tiene systemd de usuario, prueba la copia manual y marca el temporizador como no ejecutado.

[Referencia técnica oficial](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html).
