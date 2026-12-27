# Rectifica tu solución · Tu primer historial local

[Volver](../capitulos/01-primer-historial-local.md) · [Pistas](01-pistas.md)

Después de intentar, compara el resultado (los identificadores de commits variarán). Cada reto parte de una carpeta nueva comprobada; configura la identidad ficticia local indicada en la lección. Crea y guarda los archivos con el editor.

**Fácil:** para compras.txt ejecuta git status --short (?? compras.txt), git add -- compras.txt y estado nuevamente (A  compras.txt), después git commit -m 'Crea lista de compras'. Comprueba git log -1 --oneline; estado final sin líneas.

**Intermedia:** guarda agenda.txt y borrador.txt. Ejecuta git add -- agenda.txt, y comprueba que aparecen A  agenda.txt y ?? borrador.txt. Registra con git commit -m 'Crea agenda'. Historial con un registro y estado ?? borrador.txt. No uses git add . porque prepararía ambos.

**Difícil:** registra lista.txt con mensaje 'Crea lista'. Añade una línea con el editor, guarda y comprueba que M indica modificación sin preparar; ejecuta git add -- lista.txt y git status --short; debe figurar como modificación preparada. Registra con git commit -m 'Añade una tarea'. git log --oneline muestra ambos mensajes, el último primero; el estado final está limpio. Si solo hay un registro, verifica en qué etapa te detuviste. Si utilizaste otra redacción para los mensajes, es válida si explica cada cambio claramente.

El estado comprueba qué quedó sin preparar; el historial comprueba lo registrado. No borres ni vuelvas a crear historial para ocultar errores; repite en otra carpeta de práctica.

**Comprobación 3.0 (27/12/2026):** Git 2.56.1 en Linux, tres casos en carpetas temporales independientes: archivo único, selección de agenda sin incluir borrador y dos registros con estado final limpio. Comprobados estados e historial; Windows/macOS y validación pedagógica pendientes.
