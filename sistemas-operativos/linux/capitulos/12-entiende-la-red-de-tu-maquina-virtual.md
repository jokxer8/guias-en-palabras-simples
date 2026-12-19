# 12 · Entiende la red de tu máquina virtual

[← Capítulo 11](11-comprueba-espacio-y-recupera-una-copia.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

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
