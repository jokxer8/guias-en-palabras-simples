# 12 · Entiende la red de tu máquina virtual

[← Capítulo 11](11-comprueba-espacio-y-recupera-una-copia.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes del ejemplo: recuerda y prepara

Sin mirar las respuestas, explica con tus palabras qué relación tienen **dispositivo virtual y detección** con la tarea de hoy. Si recién comienzas, escribe qué crees que significan y corrige tu idea después de leer.

`lo` es la interfaz de retorno local; IPv4 y ruta por defecto corresponden al invitado, no afirman acceso a Internet.

Primero escribe una predicción sobre el ejemplo: qué observarás, qué debería permanecer igual y cómo reconocerías un resultado que no coincide. Después contrasta con la explicación y cambia solo la condición indicada en la práctica intermedia.

**Límite de la actividad:** No ajustes de red, DNS, puentes ni tráfico externo.

## Antes de seguir

Piensa en tres datos separados. La **interfaz** es el adaptador que Ubuntu puede usar; la **dirección** IPv4 identifica un extremo en la red; la **ruta por defecto** dice por dónde intentará salir el tráfico sin ruta más concreta. Consultar esos datos con `ip` no envía una prueba a Internet. Si ves adaptador pero no IPv4, registra ambas observaciones por separado.

Tu Ubuntu virtual muestra una red por cable, aunque la computadora real esté en Wi-Fi. No es una contradicción.

**Meta:** Identifica el adaptador, la dirección y la ruta sin tocar la conexión.  
**Antes de empezar:** Hazlo en el Ubuntu invitado del capítulo 04. La computadora real es el anfitrión; Ubuntu dentro de la VM es el invitado. No cambies puentes, rutas ni DNS.

## 1. Lee lo que Ubuntu ve

- **¿Por qué?** El adaptador del invitado es virtual: no te dice cómo está conectado físicamente el anfitrión.
- **¿Para qué?** Separar el diagnóstico de la VM del de tu computadora real.
- **¿Cómo?** Mira el nombre, estado y dirección IPv4 de cada interfaz; `lo` representa al propio sistema, no al exterior.
- **¿Cuándo usarlo?** Al aprender la topología de una VM o investigar por qué no tiene red.

## 2. Identifica la salida sin probar un destino externo

- **¿Por qué?** Una ruta indica por dónde saldrían los datos, no que el destino ya se comprobó.
- **¿Para qué?** Reconocer la puerta de enlace sin cambiar la configuración.
- **¿Cómo?** Lee la tabla de rutas. En una línea `default via … dev …`, `via` señala la puerta de enlace y `dev` el adaptador.
- **¿Cuándo usarlo?** Cuando quieres saber cómo está configurada la VM antes de tocar nada.

```mermaid
flowchart LR
    A["Ubuntu invitado"] --> B["Adaptador virtual"] --> C["Puerta de enlace, si existe"]
```

**El recorrido en texto:** Ubuntu invitado → Adaptador virtual → Puerta de enlace, si existe.

## Práctica

Repasa [la instalación de la VM](04-instala-linux-en-una-maquina-virtual.md) y [la diferencia entre hardware físico y virtual](05-identifica-un-dispositivo.md).

Ejecuta solo estas consultas dentro de la VM.

```bash
ip -br link
ip -br -4 address show
ip -4 route show default
```

Anota el adaptador distinto de `lo`, si tiene dirección IPv4 y si aparece una ruta IPv4 por defecto. Si no hay ruta o no hay IPv4 para el adaptador, escríbelo tal cual: la práctica permite ese resultado. Puedes mirar en la interfaz del programa de virtualización qué modo está seleccionado, sin cambiarlo.

## Un paso más

NAT permite que el invitado use una salida intermediada por la virtualización. No puedes deducir el modo solo por ver una dirección privada ni concluir que Internet o DNS funcionan mirando la ruta.

**Fuente de consulta:** [Documentación de redes de Ubuntu](https://ubuntu.com/server/docs/explanation/networking/configuring-networks/).

[Siguiente: 13 · Gestiona usuarios y permisos compartidos](13-gestiona-usuarios-y-permisos-compartidos.md)

## Comprueba tu autonomía

**Datos para las actividades:** Maqueta invitado enp0s3 10.0.2.15/24 y ruta default via 10.0.2.2; segunda ficha sin ruta default. Anfitrión usa Wi-Fi (datos inventados).

Trabaja solo en la VM indicada o con las fichas ficticias. Si un requisito no está disponible, registra «solo lectura» y no actúes en otro equipo. Para cada actividad, entrega una breve ficha con predicción, procedimiento elegido, observación, explicación y límite. No mires las soluciones hasta hacer tu intento.

| Nivel | Situación y tarea | Criterio de aceptación |
|---|---|---|
| Fácil · reconoce | En una hoja identifica adaptador, IPv4 y salida prevista. | Ficha con tres campos: interfaz, dirección y ruta sin mezclar redes físicas. |
| Intermedia · transfiere | Consulta solo `ip` dentro de la VM; si no hay ruta, marca dato ausente. | Resultados de consultas en el invitado (incluida ausencia de dato, si procede), sin ajustes de red. |
| Difícil · decide | Dibuja una topología hipotética anfitrión Wi-Fi e invitado Ethernet sin hacer cambios ni afirmar conexión a Internet. | Diagrama que distingue adaptadores y enlaces físicos/virtuales y lista qué prueba de conectividad sigue pendiente. |

Si un resultado contradice tu predicción, anota el síntoma y dos explicaciones posibles; vuelve a la definición anterior y selecciona una comprobación segura. No confundas el mensaje de una herramienta con la causa. Registra el estado final y si la práctica fue lectura o ejecución.

[Abre una pista cada vez](../PISTAS-3.0.md#capítulo-12) · [Rectifica después de intentar](../RECTIFICA-TU-SOLUCION-3.0.md#capítulo-12).

**Recuperación activa:**

- **24 horas:** Una dirección IPv4 aparece pero no hay ruta default: escribe qué se conoce y qué no, sin cambiar DNS.
- **7 días después de completar el módulo:** resuelve [el caso de recuperación del módulo 05](../EVALUACIONES-ACUMULATIVAS.md#recuperación-05); cuenta el intervalo desde el cierre del tramo, no desde sus capítulos anteriores.
- **30 días después de completar el módulo:** aborda [la transferencia del mismo módulo](../EVALUACIONES-ACUMULATIVAS.md#transferencia-05); cuenta el intervalo desde el cierre del tramo. Los intervalos son orientativos.

**Autoevaluación formativa:** 0 aún no resuelvo; 1 consulté solución; 2 utilicé pistas; 3 resolví sin ayuda; 4 lo resolví, expliqué y adapté. Si falta entorno, registra aparte «ejecución pendiente»; no equivale a nivel 0. Repite el caso sin ayuda después de corregir.



### Antes de continuar

Ya recorriste las competencias del módulo 05. Intenta [la evaluación acumulativa del módulo 05](../EVALUACIONES-ACUMULATIVAS.md#módulo-05) sin solución; usa pistas solo si hacen falta y registra ayuda. Contrasta con [la rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) y vuelve a [los capítulos del tramo](../EVALUACIONES-ACUMULATIVAS.md#módulo-05) si falta evidencia. No bloquea tu acceso a otros capítulos. [Siguiente tramo →](13-gestiona-usuarios-y-permisos-compartidos.md).
