# 01 · Instancia, servicio, esquema y conexión

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Primera consulta: DUAL y tipos

## Empieza por la idea

Piensa en un edificio con varias bibliotecas. No basta con llegar al edificio: debes saber a cuál sala entraste y con qué permiso. En Oracle Database sucede algo semejante. Hoy identificarás tu sesión y comprobarás el contexto sin crear ni modificar tablas.

## ¿Por qué?

Un mismo servidor puede ofrecer servicios distintos. Confundir tu sesión de aprendizaje con una base de trabajo puede causar daños si luego escribes datos.

## ¿Para qué?

Diferenciar instancia, base, servicio y esquema; aprender dónde introducir una consulta y comprobar que la sesión es la prevista.

## ¿Cómo?

![El cliente usa un servicio para acceder a la base mediante procesos de la instancia; el esquema organiza objetos.](../assets/01-recorrido.svg)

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

**Resultado esperado:** una fila con tres columnas. Los encabezados suelen mostrarse en mayúsculas. Los valores son específicos de la sesión real; no esperes un usuario determinado. No hubo cambio de esquema ni escritura de tablas. Si tu cliente indica error de conexión, verifica los datos de práctica con quien los proporcionó. Si la base está equivocada, cierra la sesión y abre la conexión aprobada; no ajustes configuración del servidor.

## ¿Cuándo usarlo?

Al abrir cualquier sesión Oracle y antes de trabajar con objetos de un esquema.

### Practica y comprueba

En una sesión autorizada, solicita el esquema y el servicio, sin la columna usuario. Predice cuántas filas y columnas obtendrás. Explica cuál identifica un destino lógico de conexión y cuál organiza objetos. Si solo tienes navegador, utiliza FreeSQL y anota que su entorno no es administración local.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[Instancia Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/cncpt/oracle-database-instance.html) · [SYS_CONTEXT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SYS_CONTEXT.html) · [DUAL](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/Selecting-from-the-DUAL-Table.html) · [FreeSQL](https://www.oracle.com/database/technologies/oracle-free-sql/)

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Primera consulta: DUAL y tipos
