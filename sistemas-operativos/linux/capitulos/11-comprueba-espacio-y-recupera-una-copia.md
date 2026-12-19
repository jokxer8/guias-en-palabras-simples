# 11 · Comprueba espacio y recupera una copia

[← Capítulo 10](10-instala-y-retira-un-paquete.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 12](12-entiende-la-red-de-tu-maquina-virtual.md)

## Antes de seguir

En el ejemplo, `df` responde cuánto espacio queda en el sistema de archivos y `du` cuánto ocupa una carpeta. Después `tar` reúne y recupera el archivo de prueba en destinos distintos. La huella te permite comparar lo recuperado con el original y `cmp` coteja directamente el contenido. Antes de seguir, explica qué podrías concluir si `tar` lista el nombre correcto pero `cmp` detecta una diferencia.

Hiciste una copia. ¿Puedes recuperar el archivo sin tocar el original?

**Meta:** Distingue el espacio libre del tamaño de una carpeta y restaura sin reemplazar.  
**Antes de empezar:** Usa tu Ubuntu de práctica. No uses `sudo`, carpetas personales ni copias ajenas. Ejecuta los bloques por orden en la misma terminal.

## 1. Distingue libre y ocupado

- **¿Por qué?** El espacio libre pertenece al sistema de archivos, no a una carpeta.
- **¿Para qué?** Saber si hay espacio para una copia y qué tamaño tiene tu carpeta.
- **¿Cómo?** `df -h` muestra capacidad; `du -sh` estima el espacio que usa una carpeta.
- **¿Cuándo usarlo?** Antes de copiar o restaurar archivos.

## 2. Comprueba el contenido recuperado

- **¿Por qué?** Poder listar una copia no demuestra que puedas recuperar su contenido.
- **¿Para qué?** Restaurar un archivo aparte y comparar sus bytes.
- **¿Cómo?** Crea un archivo comprimido, mira qué contiene, restaura en una carpeta nueva y compara su huella SHA-256.
- **¿Cuándo usarlo?** Cuando quieras verificar un respaldo, antes de confiarle datos importantes.

```mermaid
flowchart LR
    A["Mide el espacio"] --> B["Restaura en otra carpeta"] --> C["Compara el original con lo recuperado"]
```

**El recorrido en texto:** Mide el espacio → Restaura en otra carpeta → Compara el original con lo recuperado.

## Práctica

Crea un directorio temporal nuevo y entra en él. El bloque usa una sesión hija: si no se crea o no puede entrar en el directorio, no ejecuta el resto.

```bash
(
  laboratorio=$(mktemp -d) && cd -- "$laboratorio" || exit 1
  pwd
  mkdir original restaurado || exit 1
  printf '%s\n' 'Documento de práctica' > original/nota.txt
  df -h .
  du -sh original
  sha256sum original/nota.txt
  tar -czf copia.tar.gz -C original nota.txt &&
    tar -tzf copia.tar.gz &&
    tar -xzf copia.tar.gz -C restaurado &&
    sha256sum original/nota.txt restaurado/nota.txt &&
    cmp original/nota.txt restaurado/nota.txt
)
```

El listado del archivo comprimido debe mostrar `nota.txt`; las dos huellas deben coincidir y `cmp` no debe mostrar diferencias. Guarda la ruta que imprimió `pwd` si quieres abrir ambos archivos después.

## Un paso más

Dos copias en el mismo disco sirven para estudiar una restauración, pero no cubren la pérdida de ese disco. Una huella coincidente solo verifica el archivo comparado.

**Fuente de consulta:** [Manual de GNU Tar](https://www.gnu.org/software/tar/manual/) · [Manual de GNU Coreutils](https://www.gnu.org/software/coreutils/manual/coreutils.html).
