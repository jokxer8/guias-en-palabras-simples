# 01 · Instancia, servicio, esquema y conexión

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Para la modalidad práctica necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Si no tienes esa sesión, trabaja los ejemplos de papel de la preparación. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Fichas ficticias A usuario ALUMNO, esquema AULA_LAB, servicio PDB_LAB; B usuario LECTOR, esquema LECTURA_LAB mismo servicio. Distingue identidades y objetos. No necesitas recordar una lección precedente. Puedes responder sin equipo. Si quieres ejecutar, sigue la [preparación desde cero](../PREPARA-TU-ENTORNO.md).

**Piezas que necesitas reconocer.** SELECT elige columnas; FROM DUAL proporciona una fila auxiliar; SYS_CONTEXT consulta contexto y argumentos entre comillas simples; AS da alias.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Piensa en un edificio con varias bibliotecas. No basta con llegar al edificio: debes saber a cuál sala entraste y con qué permiso. En Oracle Database sucede algo semejante. Hoy identificarás tu sesión y comprobarás el contexto sin crear ni modificar tablas.

## ¿Por qué?

Un mismo servidor puede ofrecer servicios distintos. Confundir tu sesión de aprendizaje con una base de trabajo puede causar daños si luego escribes datos.

## ¿Para qué?

Diferenciar instancia, base, servicio y esquema; aprender dónde introducir una consulta y comprobar que la sesión es la prevista.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![El cliente usa un servicio para acceder a la base mediante procesos de la instancia; el esquema organiza objetos.](../assets/01-recorrido.svg)

</details>

### Conoce el entorno antes de escribir

- La **base de datos** conserva información en archivos persistentes. La **instancia** es memoria y procesos que administran el acceso. Una base puede tener una o más instancias según su arquitectura.
- Un **servicio** es un nombre lógico usado para conectarse a Oracle; no es necesariamente lo mismo que el nombre de la instancia. En instalaciones modernas también puedes estar conectado a una base conectable (PDB), dentro de una base contenedora.
- Un **usuario** es una identidad autenticada. El **esquema** es el conjunto de objetos asociado a un usuario. La sesión puede tener un esquema actual distinto del usuario conectado; eso no concede permisos nuevos.
- Un cliente SQL, como SQLcl, permite conectarte y enviar instrucciones al motor. En un editor web escribes SQL en el panel de código y ejecutas con su control de ejecución, no en la línea de direcciones del navegador.

### Paso 1: abre la sesión

Si ya tienes Oracle Database de práctica, abre SQLcl con la conexión de laboratorio que te proporcionaron; usa los datos autorizados de equipo, servicio y usuario, dejando que solicite la contraseña. No uses cuentas administrativas ni escribas claves en comandos. Si no dispones de servidor local, puedes utilizar [Oracle FreeSQL](https://www.oracle.com/database/technologies/oracle-free-sql/) sin instalar software para las consultas sencillas. Usa solamente datos ficticios. En un entorno web compartido el usuario y servicio pueden ser nombres asignados por la plataforma; no representan una instancia que administres.

### Paso 2: interpreta la instrucción

`SELECT` pide un resultado; `FROM` indica el origen. `DUAL` es una tabla que Oracle ofrece con una fila para evaluar expresiones. La función `SYS_CONTEXT` toma parámetros entre paréntesis; las comillas simples delimitan textos, la coma separa los dos argumentos. `'USERENV'` es el contexto incorporado de sesión; `'CURRENT_SCHEMA'`, `'SESSION_USER'` y `'SERVICE_NAME'` son los nombres de datos que pedimos. `AS` asigna un encabezado temporal al resultado. Las comas entre expresiones crean columnas distintas; el punto y coma final delimita la instrucción en SQLcl y editores que lo admiten.

Antes de ejecutar, predice cuántas filas aparecerán y qué valores podrían variar según la conexión.

```sql
SELECT SYS_CONTEXT('USERENV', 'SESSION_USER') AS usuario,
       SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AS esquema,
       SYS_CONTEXT('USERENV', 'SERVICE_NAME') AS servicio
FROM DUAL;
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** una fila con tres columnas. Los encabezados suelen mostrarse en mayúsculas. Los valores son específicos de la sesión real; no esperes un usuario determinado. No hubo cambio de esquema ni escritura de tablas. Si tu cliente indica error de conexión, verifica los datos de práctica con quien los proporcionó. Si la base está equivocada, cierra la sesión y abre la conexión aprobada; no ajustes configuración del servidor.

</details>

## ¿Cuándo usarlo?

Al abrir cualquier sesión Oracle y antes de trabajar con objetos de un esquema.

## Tres retos independientes

Si estudias en papel, utiliza fichas (usuario, esquema, servicio) A (ALUMNO,AULA_LAB,PDB_LAB) y B (LECTOR,LECTURA_LAB,PDB_LAB); no son resultados observados. En laboratorio empieza cada caso en sesión autorizada. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Consulta esquema actual con alias. | Devuelve una sola fila con esquema y alias, sin mostrar credenciales. |
| Intermedio | Consulta usuario y servicio; registra número de filas/columnas, no datos sensibles. | Registra una fila con ambas columnas y explica qué representa cada una. |
| Difícil | En dos sesiones de laboratorio autorizadas compara esquema y servicio, sin afirmar diferencias no verificadas; explica instancia vs servicio vs esquema. | Compara valores reales observados o indica falta de segunda sesión sin deducir diferencias no verificadas. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tus resultados](../practicas/01-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. SELECT elige columnas. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En una sesión autorizada, solicita el esquema y el servicio, sin la columna usuario. Predice cuántas filas y columnas obtendrás. Explica cuál identifica un destino lógico de conexión y cuál organiza objetos. Si solo tienes navegador, utiliza FreeSQL y anota que su entorno no es administración local.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[Instancia Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/cncpt/oracle-database-instance.html) · [SYS_CONTEXT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SYS_CONTEXT.html) · [DUAL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Selecting-from-the-DUAL-Table.html) · [FreeSQL](https://www.oracle.com/database/technologies/oracle-free-sql/)

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ficha A usuario ALUMNO, esquema AULA_LAB, servicio PDB_LAB, ficha B usuario LECTOR, esquema LECTURA_LAB mismo servicio: distingue campos.
- **7 días:** Formula consulta SYS_CONTEXT para usuario/esquema/servicio.
- **30 días:** Ficha C servicio NOMINA: decide no escribir; explica que cambiar esquema no concede permiso.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 02](02-consulta-inicial-dual-y-tipos.md).
