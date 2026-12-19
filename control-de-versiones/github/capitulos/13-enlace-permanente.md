# 13 · Comparte un enlace que no cambie

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](12-revisar-un-cambio-pequeno.md) · [Siguiente →](14-revertir-un-cambio.md)

**Antes de empezar:** Reconoce un commit y la rama predeterminada. La práctica de lectura usa la guía pública. Consulta: [03](03-primer-commit.md), [12](12-revisar-un-cambio-pequeno.md).

**Meta:** Compartir una revisión concreta de un archivo desde el navegador. No necesitas permisos de edición. **Tiempo estimado:** 8 minutos.

El nombre `main` señala lo que haya ahora en una rama; un identificador de commit señala un registro concreto. Pueden abrir el mismo archivo hoy y mostrar contenidos diferentes después de otra edición. `y` permite pasar del enlace de la rama a la referencia fija.

## 1. Distingue el enlace de una rama del enlace de un commit

**¿Por qué?** La rama predeterminada avanza con el proyecto. Si citas un archivo de esa rama, el lector puede ver algo distinto más adelante.

**¿Para qué?** Para señalar exactamente qué documento revisaste o entregaste.

**¿Cómo?** Abre el [capítulo 12 en la rama main](12-revisar-un-cambio-pequeno.md) y el [mismo capítulo en su revisión de publicación](https://github.com/jokxer8/guias-en-palabras-simples/blob/3eaaab8eaa99efeb98aa59f85d56524cca18da30/github/capitulos/12-revisar-un-cambio-pequeno.md). Compara el segmento que aparece justo después de `/blob/`: en un enlace dice `main`; en el otro hay un identificador de commit. Pueden mostrar el mismo contenido si ese archivo no cambió: la diferencia está en cuál revisión señala cada dirección.

**¿Cuándo usarlo?** Usa la rama para enviar la guía vigente; usa el commit para respaldar una revisión, una entrega o un informe.

![Maqueta: Guía vigente; …/blob/main/…; Sigue la rama; Revisión fija; …/blob/3eaaab8…/github/…; Apunta a un commit.](../../../assets/interfaz/13-1-enlace-permanente.svg)

## 2. Copia y verifica tu propio enlace fijo

**¿Por qué?** Copiar la dirección que ya ves no la convierte en permanente.

**¿Para qué?** Para que otras personas puedan abrir la misma revisión del archivo, si tienen acceso.

**¿Cómo?** En la página del archivo en GitHub, pulsa `y` sin tener el cursor en un campo de texto. Copia la URL completa y ábrela en otra pestaña. Si el atajo está desactivado, abre el historial del archivo, elige el commit pertinente y navega al archivo en esa revisión. Verifica que la dirección use el identificador del commit y no la rama. El enlace no concede acceso a repositorios privados.

**¿Cuándo usarlo?** Antes de enviar evidencia cuyo contenido no debe cambiar; conserva además el enlace vigente si la otra persona necesita seguir futuras ediciones.

![Maqueta: Página del archivo; Tecla y; No uses el cuadro de búsqueda; Barra de direcciones; /blob/ + commit; Copia la URL completa.](../../../assets/interfaz/13-2-enlace-permanente.svg)

**Ponlo a prueba:** Si tienes que citar las instrucciones que otra persona revisó hoy, decide qué URL compartirías y cómo explicarías el motivo sin usar el atajo como justificación.

**Comprueba:** Entrega dos enlaces para el mismo archivo y explica cuál usarías para una entrega y cuál para consultar la versión vigente.

[GitHub Docs: enlaces permanentes](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)
