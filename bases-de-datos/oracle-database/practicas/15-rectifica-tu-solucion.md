# 15 · Rectifica tu solución

[Regresa al enunciado](../capitulos/15-contexto-sql-dinamico-enlaces-y-permisos.md)

Expectativas razonadas; no son salidas de un motor.

## Fácil

DECLARE total NUMBER; BEGIN EXECUTE IMMEDIATE 'SELECT :n * :p FROM dual' INTO total USING 2,12; DBMS_OUTPUT.PUT_LINE(total); END; (cliente con salida habilitada). Esperado 24; con n=0 y p=12, total 0. La consulta estática bastaría aquí; si sustituyes multiplicación por suma da 14. Reintento 3,7 da 21.

## Intermedia

SELECT SYS_CONTEXT('USERENV','SESSION_USER'), SYS_CONTEXT('USERENV','CURRENT_SCHEMA') FROM dual; una fila LECTOR/CATALOGO en el supuesto. No acredita permiso a tabla: comprobar privilegio específico/autorización. Reintento: usuario AUTOR esquema CATALOGO; identidad difiere pese al mismo esquema.

## Difícil

Rechaza REMOTO hasta confirmar autorización específica y destino. Solo plantilla local aprobada; valor 4 por bind. No crear enlaces ni conceder DBA. Un identificador arbitrario no se parametriza como valor; opciones fijas validadas. Reintento: LOCAL autorizado y mínimo 0 -> consulta local parametrizada.

## Recuperación después del intervalo

- 24 h: 36.
- 7 días: ANA.
- 30 días: Rechazar objeto; valores válidos no autorizan estructura o acceso.

## Contraprueba de diseño

[Comprobaciones de datos y decisiones 15–16](verificar_15_16.py). Modelo documental con datos ficticios; no ejecuta el motor ni acredita recuperación real.
