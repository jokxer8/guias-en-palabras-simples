# 15 · Contexto, SQL dinámico y permisos

[← Capítulo 14](14-diccionario-indices-planes-y-particiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-data-pump-y-recuperacion.md)

## Antes de empezar: recupera y anticipa

Un informe puede cambiar parámetros sin modificar su diseño. Recupera [bloques](08-bloques-plsql-y-variables.md), [parámetros](10-procedimientos-y-funciones.md) y [diccionario](14-diccionario-indices-planes-y-particiones.md). Objetivo: diferenciar datos de texto de consulta y justificar que una identidad puede o no acceder a un recurso.

## Las piezas antes de escribir código

- SQL estático tiene estructura conocida; dinámico se prepara a partir de texto al ejecutar. EXECUTE IMMEDIATE ejecuta una sentencia escrita como cadena entre comillas simples. Un marcador :precio representa un valor, no un nombre de tabla. INTO recibe una fila y USING vincula valores por posición en este SELECT. NUMBER es numérico; := asigna valor. DBMS_OUTPUT.PUT_LINE presenta resultado; activa salida en cliente autorizado como en 08. El delimitador / se escribe en una línea aparte solo en clientes de script que lo requieren, no forma parte del bloque.
- SYS_CONTEXT('USERENV','SESSION_USER') identifica usuario de sesión; CURRENT_SCHEMA indica esquema por defecto para resolver objetos. No acredita acceso. Un enlace de base de datos permite referenciar objetos remotos como tabla@enlace; solo panorama, no se crean enlaces. Identificadores no se sustituyen con binds: preferir consultas fijas, elegir plantillas autorizadas si cambia la estructura y no concatenar texto de usuarios. No concedas permisos ni uses cuentas privilegiadas.

## Observa, predice y comprueba

Una sala plantea un cálculo de 3 entradas a 8 pesos. En PL/SQL de práctica:

```sql
DECLARE
  total NUMBER;
BEGIN
  EXECUTE IMMEDIATE 'SELECT :n * :p FROM dual'
    INTO total USING 3, 8;
  DBMS_OUTPUT.PUT_LINE(total);
END;
/
```

El texto no cambia; los valores se entregan aparte en USING. DUAL aporta una fila. En papel puedes trazar el cálculo; el SQL fijo también bastaría en este caso.

Predice salida con 3 y 8 y luego con 0 y 8. Para una consulta de contexto, decide si conocer el esquema prueba permiso SELECT.

<details><summary>Resultado esperado y explicación</summary>

24 y 0. El esquema de resolución no acredita privilegios; verificar el permiso y el destino autorizado de manera independiente.

</details>

Si cambias * por +, el caso 3 y 8 da 11. Restaura multiplicación y vuelve a probar. No fuerces SQL dinámico cuando la consulta estática basta.

<details><summary>Mapa visual después de tu predicción</summary>

![Plantilla SQL → Valores vinculados → Permiso confirmado](../assets/15-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con los datos completos de cada caso; si no tienes motor, escribe consulta o traza y marca ejecución pendiente. Nunca uses datos reales, infraestructura compartida ni credenciales. Entrega razonamiento y predicción antes de consultar rectificación; compara casos de aceptación con tu evidencia.

### Fácil

En papel adapta el bloque guiado para calcular el costo total de dos entradas a 12 pesos cada una. Usa SQL fijo 'SELECT :n * :p FROM dual' con bind de 2 y 12; traza orden de USING, salida predicha. Cambia solo n a 0 y repite. Entrega bloque y explica por qué no concatenar valores.

### Intermedia

Ficha de una sesión ficticia: SESSION_USER=LECTOR; CURRENT_SCHEMA=CATALOGO; SERVICE_NAME=LAB. Redacta consulta SYS_CONTEXT que muestre identidad y esquema en dos columnas. Explica por qué no equivalen y cómo evaluar permiso SELECT sobre una tabla. Caso negativo: esquema correcto e identidad distinta; no deduzcas autorización.

### Difícil

Dos destinos ficticios: LOCAL permite leer CATALOGO; REMOTO sin permiso verificado. Una petición de informe nombra REMOTO y valor mínimo 4. Decide si ejecutar enlace remoto. Presenta lista permitida de opciones, tratamiento del valor y evidencia requerida. Caso negativo: destino no registrado e identidad sin permiso; rechazo sin petición de permisos amplios.

[Pistas progresivas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Separa entorno y alcance técnico; no es nota acumulativa.

- **24 h:** Usa la plantilla dinámica anterior con 4 y 9.
- **7 días:** SESSION_USER=ANA y CURRENT_SCHEMA=LAB: cuál representa identidad?
- **30 días:** Informe pide objeto no registrado, aunque el valor 3 es válido: qué decides?

Consulta las claves de recuperación después del intento.

**Validación documental:** referencias oficiales cotejadas; motor pendiente. [Contraprueba de diseño](../practicas/15-rectifica-tu-solucion.md#contraprueba-de-diseño).

[SQL dinámico](https://docs.oracle.com/en/database/oracle/oracle-database/26/lnpls/native-dynamic-sql.html) · [SYS_CONTEXT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SYS_CONTEXT.html)

[← Capítulo 14](14-diccionario-indices-planes-y-particiones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 16 →](16-data-pump-y-recuperacion.md)
