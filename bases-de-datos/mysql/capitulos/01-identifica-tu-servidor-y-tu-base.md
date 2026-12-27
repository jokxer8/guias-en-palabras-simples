# 01 · Identifica tu servidor y la base seleccionada

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda que un cliente se conecta al motor, no contiene necesariamente los datos. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. VERSION() lee servidor; DATABASE() devuelve contexto y USE selecciona base existente autorizada.

**Predice antes de ejecutar:** Qué puede devolver DATABASE() si no seleccionaste ninguna? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Confirma dónde estás antes de consultar

La ventana donde escribes no garantiza que estés en la base correcta. Primero comprobarás la versión del servidor de práctica y la base seleccionada, sin crear ni cambiar tablas.

## ¿Por qué?

En una cafetería de prueba, el cliente se abre correctamente, pero eso no dice a qué servidor te conectaste ni si estás en la base que esperabas.

## ¿Para qué?

Leer versión, contexto y selección antes de consultar el catálogo.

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

Contexto y datos ficticios: Dos fichas ficticias: sesión A sin base, sesión B sobre cafeteria_lab autorizada.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | En lectura, escribe qué consulta permite conocer versión y base de A. |
| Intermedia | Compara ambas fichas: identifica qué columna debe variar y cuál permanecer si ambas usan mismo servidor. |
| Difícil | Una tercera sesión indica una base no autorizada: diseña comprobación y decisión sin modificar datos ni permisos. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Elige tipos para precios, texto y datos ausentes](02-elige-tipos-para-precios-texto-y-datos-ausentes.md).
