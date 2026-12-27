# 01 · Identifica tu servidor y la base seleccionada

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de comenzar

Un ejemplo de papel: versión 8.4, conexión A sin base, B con cafeteria_lab. Explica cuál contexto usarías; no necesitas instalar nada para decidir. Puedes responder en papel, sin saber comandos. Si dispones de laboratorio, sigue la [preparación desde cero](../PREPARA-TU-ENTORNO.md). VERSION() lee la versión del servidor; DATABASE() devuelve contexto y USE selecciona base existente autorizada.

**Predice antes de ejecutar:** Qué puede devolver DATABASE() si no seleccionaste ninguna? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Confirma dónde estás antes de consultar

La ventana donde escribes no garantiza que estés en la base correcta. Primero comprobarás la versión del servidor de práctica y la base seleccionada, sin crear ni cambiar tablas.

## ¿Por qué?

En una cafetería de prueba, el cliente se abre correctamente, pero eso no dice a qué servidor te conectaste ni si estás en la base que esperabas.

## ¿Para qué?

Leer versión, contexto y selección antes de consultar el catálogo. Dos servidores distintos pueden tener exactamente la misma versión y nombres de bases iguales; VERSION() no identifica por sí solo el servidor. Comprueba primero la conexión (host y puerto, o perfil de conexión) contra el laboratorio autorizado. Un perfil es la configuración que indica a qué servicio te conectas; no publiques el nombre interno ni las credenciales.

## ¿Cómo?

![Cliente mysql → servidor MySQL → base seleccionada](../assets/01-recorrido.svg)

**Antes de ejecutar:** `VERSION()` pregunta la versión del motor, `DATABASE()` lee el contexto actual y `USE` cambia la base seleccionada solo para esa conexión. Si abres una sesión sin base, predice el resultado antes de ejecutar la primera consulta. Si `DATABASE()` devuelve `NULL`, significa que todavía no elegiste ninguna. Después compara el antes y el después; no necesitas inventar una base si el laboratorio no la tiene.

Conéctate con el cliente `mysql` a un servidor de práctica que ya tengas configurado y pide que la contraseña se ingrese por separado, nunca escrita en el comando. No uses una base de producción. Ejecuta estas consultas dentro del cliente; en la tercera línea usa `cafeteria_lab` solo si la base ya existe en tu laboratorio y tienes permiso. Si no, detente después de comprobar versión y contexto.

```sql
SELECT VERSION() AS version_servidor, DATABASE() AS base_actual;
-- Solo si la base de práctica ya existe y tienes acceso:
USE cafeteria_lab;
SELECT DATABASE() AS base_actual;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** La primera columna muestra la versión del servidor, no la del cliente. Si no habías seleccionado una base, DATABASE() devuelve NULL; después de USE debe indicar cafeteria_lab.

</details>

## ¿Cuándo usarlo?

Al empezar una sesión de MySQL o antes de ejecutar una consulta sobre pedidos. Para aprender SELECT sin instalar un motor, ve primero a la ruta SQL.

## Ensayo guiado

Abre una sesión sin base predeterminada y otra con tu base de práctica seleccionada. Compara las dos primeras consultas sin modificar tablas.

### Investiga y modifica

Compara dos sesiones de laboratorio del mismo servidor sin crear tablas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Dos fichas ficticias del servidor autorizado A-laboratorio: sesión A sin base, sesión B sobre cafeteria_lab. La sesión C pertenece a B-externo, que no fue autorizado.

**Preparación de la práctica:** usa las fichas ficticias del contexto. Si cuentas con laboratorio autorizado, consulta únicamente la versión y base actual con el comando que acabas de estudiar. No necesitas crear tablas ni escribir datos en este capítulo.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | En lectura, escribe qué consulta permite conocer versión y base de A. |
| Intermedia | Compara ambas fichas: identifica qué columna debe variar y cuál permanecer si ambas usan mismo servidor. |
| Difícil | Una tercera sesión muestra la misma versión 8.4, pero su conexión es al servidor ficticio B-externo (no autorizado) y también dice cafeteria_lab. Explica por qué esos dos valores no bastan y qué decisión tomas sin cambiar nada. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ficha A versión 8.4, base NULL; B misma versión, base taller_lab. Escribe consulta de contexto.
- **7 días:** Compara A y B; explica cuál cambio ocurrió solo en la sesión.
- **30 días:** Ficha C base ventas_real: detén la práctica y confirma taller_lab con consulta de lectura, sin escribir.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente, después de practicar:** [Capítulo 02](02-elige-tipos-para-precios-texto-y-datos-ausentes.md).
