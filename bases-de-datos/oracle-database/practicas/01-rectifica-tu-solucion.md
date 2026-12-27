# Rectifica tu solución · Instancia, servicio, esquema y conexión

[Volver al capítulo](../capitulos/01-instancia-servicio-esquema-y-conexion.md) · [Pistas](01-pistas.md)

```sql
SELECT SYS_CONTEXT('USERENV', 'CURRENT_SCHEMA') AS esquema,
       SYS_CONTEXT('USERENV', 'SERVICE_NAME') AS servicio
FROM DUAL;
```

Se espera una fila con dos columnas; esquema organiza objetos, servicio identifica el destino lógico de acceso. Los valores dependen de cada sesión. No publiques nombres internos de conexión; una anotación local basta.


## Rectificación de los tres retos 3.0

DUAL da una fila; nombres dependen de sesión. Cambiar columna no cambia esquema. Servicio es destino lógico, esquema agrupa objetos, instancia ejecuta motor.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/01-instancia-servicio-esquema-y-conexion.md)

## Diagnóstico de la regla y repetición breve

DUAL una fila auxiliar; SYS_CONTEXT recupera valores de sesión, alias cambia encabezado. Instancia administra, servicio destino lógico.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
SELECT SYS_CONTEXT('USERENV','CURRENT_SCHEMA') AS esquema FROM DUAL;
SELECT SYS_CONTEXT('USERENV','SESSION_USER') AS usuario, SYS_CONTEXT('USERENV','SERVICE_NAME') AS servicio FROM DUAL;
SELECT SYS_CONTEXT('USERENV','CURRENT_SCHEMA') AS esquema, SYS_CONTEXT('USERENV','SERVICE_NAME') AS servicio FROM DUAL;
~~~

Fácil una fila con esquema AULA_LAB para ficha A, intermedia ALUMNO/PDB_LAB; difícil ficha B LECTURA_LAB mismo PDB_LAB, no implica distinta instancia. Los valores ficticios no son salidas del motor. Si observas un servicio no autorizado, detén antes de escribir. DUAL proporciona la fila auxiliar; alias no cambia contexto.
