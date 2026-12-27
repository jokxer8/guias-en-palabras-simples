# 12 · Separa roles, privacidad y operación

[Inicio](../README.md) · [← Anterior](11-comprueba-una-copia-antes-de-restaurar.md) · [Índice](README.md)

En un taller, Compras necesita el código y precio de una pieza, no las notas internas de contabilidad. No basta con esconder esas notas en una pantalla: el acceso debe limitarse en la base de datos.

## Recupera y prepara

Recuerda base, usuario y esquema. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. VIEW define consulta; rol recibe permisos específicos; cuenta administradora no sirve para demostrar rechazo.

**Predice antes de ejecutar:** Puede una aplicación que oculta columnas proteger datos si la cuenta tiene acceso a la tabla? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Un usuario identifica a una persona o aplicación dentro de una base. Un rol agrupa permisos. Una vista almacena una consulta que presenta las columnas y filas elegidas; no es necesariamente una copia de los datos. `CREATE VIEW` define esa consulta; `AS` introduce su definición. `SELECT` elige columnas y `FROM` identifica la tabla. `dbo.` es un esquema, el punto separa el nombre del esquema y el objeto, y las comas separan columnas. Para administrar permisos necesitas autorización y una base de laboratorio. La prueba de acceso debe hacerse con una cuenta de prueba no administradora y sin otros permisos más amplios.

## ¿Por qué?

Un permiso demasiado amplio puede exponer información no necesaria aunque una aplicación la oculte.

## ¿Para qué?

Para definir una vista mínima y una prueba positiva y negativa de acceso.

## ¿Cómo?

![Identifica la necesidad → Limita columnas y acceso → Verifica sí y no](../assets/12-separa-roles-privacidad-y-operacion.svg)

En SSMS, con autorización, usa una base de laboratorio que contenga una tabla ficticia `dbo.piezas_privacidad` con columnas `codigo`, `precio` y `nota_interna`. Ejecuta la definición como lote independiente y solo si no existe ya esa vista.

```sql
CREATE VIEW dbo.catalogo_compras AS
SELECT codigo, precio FROM dbo.piezas_privacidad;
```

En el laboratorio, un administrador puede asignar al rol específico de compras permiso SELECT sobre la vista, sin otorgar acceso adicional a la tabla. Verifica que vista y tabla compartan propietario para el caso habitual de la cadena de propiedad. Desde una sesión separada con un usuario que solo pertenezca al rol limitado, prueba:

```sql
SELECT codigo, precio FROM dbo.catalogo_compras;
SELECT codigo, precio, nota_interna FROM dbo.piezas_privacidad;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

La primera consulta debe mostrar código y precio; la segunda debe ser rechazada. Si ambas funcionan, revisa roles y permisos efectivos con el administrador. No uses una cuenta propietaria o administradora para comprobar la restricción. Los permisos limitan acceso, no sustituyen cifrado, auditoría ni respaldo; ocultar parte de un texto con enmascaramiento tampoco es un control de acceso por sí solo. Registra resultados sin copiar datos sensibles.

</details>

## ¿Cuándo usarlo?

Cuando una función necesita solo una parte de los datos y debes demostrar que se mantuvo el mínimo acceso.

## Ensayo guiado

Un rol de almacén necesita código y existencias, no precios de compra. Diseña qué columnas tendría su vista y las dos pruebas de acceso. No modifiques roles ni esquemas de producción.

### Investiga y modifica

Diseña vista con dos columnas distintas y revisa los permisos efectivos. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tabla ficticia insumos con codigo,existencias,coste_interno; rol almacén sin otro permiso.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña vista con código y existencias. |
| Intermedia | Define prueba positiva y prueba negativa contra tabla de origen. |
| Difícil | Expón qué revisar si ambas consultas funcionan, sin conceder permiso adicional ni cambiar producción. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Insumos(codigo,cantidad,coste): diseña vista código/cantidad.
- **7 días:** Cuenta limitada de laboratorio: prueba vista positiva y tabla origen negativa.
- **30 días:** Vista y tabla funcionan para la cuenta limitada: revisa roles/privilegios efectivos, no amplíes acceso. Explica por qué la vista sola no limita.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[Roles de base de datos](https://learn.microsoft.com/en-us/sql/relational-databases/security/authentication-access/database-level-roles) · [Permisos de objeto](https://learn.microsoft.com/en-us/sql/t-sql/statements/grant-object-permissions-transact-sql) · [Enmascaramiento](https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/) (67–69,74,76,91–92,94,96,100–104,106,108,110 como panorama según edición).

[← Anterior](11-comprueba-una-copia-antes-de-restaurar.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 13](13-practica-facil-consulta-el-catalogo.md).
