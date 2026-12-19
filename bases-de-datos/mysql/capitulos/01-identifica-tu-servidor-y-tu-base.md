# 01 · Identifica tu servidor y la base seleccionada

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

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

**Resultado esperado:** La primera columna muestra la versión del servidor, no la del cliente. Si no habías seleccionado una base, DATABASE() devuelve NULL; después de USE debe indicar cafeteria_lab.

## ¿Cuándo usarlo?

Al empezar una sesión de MySQL o antes de ejecutar una consulta sobre pedidos. Para aprender SELECT sin instalar un motor, ve primero a la ruta SQL.

### Practica y comprueba

Abre una sesión sin base predeterminada y otra con tu base de práctica seleccionada. Compara las dos primeras consultas sin modificar tablas.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Elige tipos para precios, texto y datos ausentes](02-elige-tipos-para-precios-texto-y-datos-ausentes.md).
