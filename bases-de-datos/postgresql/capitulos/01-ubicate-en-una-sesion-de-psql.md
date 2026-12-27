# 01 · Ubícate en una sesión de psql

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda que el cliente y el servidor son distintos. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. El comando de cliente conninfo empieza con barra invertida; current_database() y current_user preguntan al servidor.

**Predice antes de ejecutar:** Qué diferencias esperas entre conexión y rol efectivo? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Dos maneras de preguntar dónde estás

El nombre «estaciones» podría aparecer en más de una base. Aprenderás a confirmar qué base tienes abierta y con qué rol (la identidad con la que estás trabajando) antes de consultar una tabla.

## ¿Por qué?

En el laboratorio de bicicletas, dos bases pueden tener una tabla que se llama estaciones. El nombre de la tabla no te dice en qué base estás.

## ¿Para qué?

Leer la base y el rol de la sesión antes de trabajar.

## ¿Cómo?

![Terminal psql → sesión → base y rol](../assets/01-recorrido.svg)

Abre `psql` contra una base de práctica ya configurada. Dentro del cliente, `\conninfo` describe la conexión y no es SQL; se escribe solo en su línea, sin punto y coma. La segunda línea sí es SQL, termina con punto y coma y también puede ejecutarse en un cliente gráfico.

**Antes de ejecutar:** Lee cada línea como una pregunta distinta: `\conninfo` se la haces al cliente; `SELECT` se la haces al servidor. Anota el nombre de la base que crees haber abierto y el rol que esperas. Si no coincide, revisa la conexión en vez de empezar a modificar datos.

```text
\conninfo
SELECT current_database() AS base_actual, current_user AS rol_efectivo;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** La primera línea describe la conexión. La segunda muestra, por ejemplo, bicicletas_lab y un rol de práctica. No esperes esos nombres si en tu instalación los elegiste distintos.

</details>

## ¿Cuándo usarlo?

Al abrir psql o al comparar dos entornos. El comando del cliente es útil por terminal; la consulta SQL sirve también en aplicaciones que conectan a PostgreSQL.

## Ensayo guiado

Anota la base y el rol efectivo. Si tienes acceso a otra base de laboratorio del mismo servidor, abre otra sesión y repite la consulta.

### Investiga y modifica

Abre otra sesión de laboratorio solo si está autorizada y compara el contexto. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Dos fichas ficticias: laboratorio bicicletas_lab de rol lector_lab y taller_lab de rol mantenedor_lab.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Indica qué consultas leen base y rol sin modificar datos. |
| Intermedia | Distingue ambos resultados y explica qué comando pertenece al cliente. |
| Difícil | Al abrir una sesión cuya base se desconoce, documenta cómo verificar y detenerte si rol o base no coincide; no cambies permisos. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://www.postgresql.org/docs/18/app-psql.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Elige tipos exactos y booleanos](02-elige-tipos-exactos-y-booleanos.md).
