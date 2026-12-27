# 11 · Comprueba una copia antes de restaurar

[Inicio](../README.md) · [← Anterior](10-agrupa-cambios-con-una-transaccion.md) · [Índice](README.md)

Una copia de una base de prueba puede parecer correcta aunque no sepamos todavía si se recuperan sus datos. Usaremos dos comprobaciones que no restauran ni reemplazan una base.

## Recupera y prepara

Recuerda separación de base, disco y entorno de práctica. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. BACKUP DATABASE crea respaldo, COPY_ONLY no altera cadena habitual, CHECKSUM comprueba páginas y flujo disponible; VERIFYONLY no restaura; FILELISTONLY enumera archivos.

**Predice antes de ejecutar:** Una verificación exitosa prueba que una aplicación puede leer cada fila restaurada? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

En SSMS abre una consulta conectada a una instancia de laboratorio. Prepara previamente una base ficticia llamada `GuiasCopia11` y una carpeta para respaldos que el servicio de SQL Server pueda escribir y leer. `BACKUP DATABASE` crea una copia, `TO DISK = N'…'` indica la ruta vista por el servidor; `N` conserva texto Unicode y las comillas simples encierran la ruta. `WITH COPY_ONLY` evita alterar la base de una futura copia diferencial y `CHECKSUM` solicita comprobaciones de integridad. La coma separa estas opciones. `RESTORE VERIFYONLY` verifica la copia sin restaurar; `RESTORE FILELISTONLY` muestra los archivos lógicos que contiene. Cambia la ruta de ejemplo por una ruta nueva y no reutilices un archivo existente.

## ¿Por qué?

Ver una copia en la carpeta no dice si el motor puede leerla.

## ¿Para qué?

Para distinguir un archivo verificable de una base cuya recuperación ha sido probada.

## ¿Cómo?

![Haz la copia → Verifica el archivo → Prueba en un destino nuevo](../assets/11-comprueba-una-copia-antes-de-restaurar.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
BACKUP DATABASE GuiasCopia11
TO DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak'
WITH COPY_ONLY, CHECKSUM;
RESTORE VERIFYONLY
FROM DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak'
WITH CHECKSUM;
RESTORE FILELISTONLY
FROM DISK = N'C:\GuiasPruebas\GuiasCopia11-nueva.bak';
```

Si la verificación pasa, anota el mensaje y los nombres de los archivos lógicos; no declares la recuperación probada. Para confirmarla en laboratorio, el siguiente paso es restaurar con otro nombre y ubicaciones nuevas, sin reemplazar ninguna base, y comparar filas conocidas. Una importación CSV carga filas de intercambio; no sustituye una restauración completa. Un error de ruta puede indicar que la cuenta del servicio no ve esa carpeta, aunque tú sí la veas.

## ¿Cuándo usarlo?

Después de generar una copia y antes de ensayar la recuperación en un destino aislado.

## Ensayo guiado

Dos copias verificadas guardan versiones diferentes de una lista de turnos. Define cómo demostrar que recuperaste la versión que incluye el último turno sin tocar el original.

### Investiga y modifica

Cambia solo el nombre del archivo de laboratorio, nunca sobrescribas una copia existente. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Caso de papel de base GuiasCopiaNueva y ruta privada de laboratorio autorizada, copia nueva .bak.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña comando BACKUP con COPY_ONLY y CHECKSUM. |
| Intermedia | Describe VERIFYONLY y FILELISTONLY sobre la nueva copia; conserva mensajes sin datos sensibles. |
| Difícil | Diseña restauración posterior aislada que valide filas y permisos; explica por qué no debe confundirse con verificación del archivo. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Caso de papel base Guías_lab, archivo nuevo respaldado.bak en ubicación aprobada: diseña copia.
- **7 días:** Distingue VERIFYONLY y FILELISTONLY y registra evidencias esperadas.
- **30 días:** Plan de recuperación base aislada donde faltan permisos: qué comprobar después de restaurar y por qué archivo válido no es recuperación certificada?

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutó en SQL Server; los resultados indicados son los esperados.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/statements/backup-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/): 11,51,64–65,71,75,77,89,95,99,107.

[← Anterior](10-agrupa-cambios-con-una-transaccion.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 12](12-separa-roles-privacidad-y-operacion.md).
