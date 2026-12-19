# 21 · Prácticas difíciles: recupera un servicio de laboratorio

[Anterior](20-practicas-intermedias-prepara-una-carpeta-compartida-y-recupera-sus-datos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de seguir

Vuelve a la cadena de los capítulos 17 y 18: estado → escucha local → respuesta → evidencia después del reinicio. En paralelo, una **copia de referencia** permite contrastar el contenido servido. Antes de empezar, separa en tu ficha los datos que prueban la reparación de los que prueban que sobreviven al reinicio.

Un servicio web local del aula no arranca. La página y su copia siguen en disco. Debes encontrar la causa y demostrar que el servicio y el contenido se recuperan tras reiniciar.

## ¿Por qué?

Un proceso activo no garantiza que sirva la página correcta, y una reparación en la sesión actual podría no persistir.

## ¿Para qué?

Para separar una avería de configuración de una pérdida de archivos y dejar evidencia de ambas comprobaciones.

## ¿Cómo?

Usa una máquina virtual Linux desechable con instantánea, systemd de usuario, Python 3 y curl. Crea una página de prueba y una copia independiente dentro de la VM. Configura un servicio de usuario que escuche solo en `127.0.0.1`, con una carpeta de trabajo que no exista. Comprueba el fallo con estado y registro. Corrige solo la ruta, compara la respuesta con la copia y comprueba lo mismo después de reiniciar la VM e iniciar sesión. No uses el NAS, tu equipo principal, una red pública ni privilegios de administrador.

![Recorrido: Lee el registro, Corrige una causa, Reinicia y compara](../assets/21-esquema.svg)

## ¿Cuándo usarlo?

Cuando quieres verificar que una reparación es repetible sin arriesgar un servicio real.

## Comprueba tu resultado

Conserva el primer error, la ruta corregida, los identificadores de arranque antes y después, el estado y una comparación de bytes exitosa en ambos arranques. Si no reiniciaste, marca persistencia pendiente.

Intenta resolverlo primero. Si te atoras, abre [Pistas](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-pistas.md). Al terminar, abre [Rectifica tu solución](21-practicas-dificiles-recupera-un-servicio-de-laboratorio-rectifica-tu-solucion.md) y compara tus evidencias.

## Un paso más

Un servicio de usuario que vuelve después de iniciar sesión no demuestra que atienda peticiones antes del inicio de sesión.

**Fuentes:** [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Directorio de trabajo](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html) · [Servidor de práctica de Python](https://docs.python.org/3/library/http.server.html).
