# 01 · ¿Qué es Linux y dónde lo usas?

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-elige-y-prueba-linux.md)

## De qué trata este capítulo

Cuando guardas una nota ves el editor, no todo lo que ocurre por debajo. Este capítulo separa esas capas: el **núcleo** coordina el equipo; una **distribución** lo reúne con las herramientas que hacen utilizable el sistema; el **escritorio** es la parte gráfica con la que interactúas. No hace falta abrir una terminal: vas a reconocer qué papel cumple cada pieza en una situación conocida.

**Antes de empezar:** No necesitas Linux, una cuenta ni instalar nada.

**Meta:** distinguir el núcleo, la distribución y el escritorio. **Tiempo:** 8 minutos. No necesitas instalar nada.

## 1. El núcleo hace de puente con el equipo

- **¿Por qué?** Un programa no tiene que saber cómo funciona cada teclado o cada disco.
- **¿Para qué?** El núcleo (o *kernel*) coordina recursos como la memoria, el procesador y los dispositivos para que los programas puedan trabajar.
- **¿Cómo?** Imagina que guardas una nota. Tú usas el editor; el sistema pide que se guarde y el núcleo coordina la escritura en el almacenamiento mediante el controlador. Mira qué parte ves y cuál trabaja debajo.
- **¿Cuándo usarlo?** Cuando alguien diga «Linux». En sentido estricto habla del núcleo; en una conversación puede referirse a todo el sistema.

![Esquema de una nota guardada: editor, núcleo y almacenamiento.](../assets/01-capas.svg)

## 2. El mismo tipo de núcleo, sistemas diferentes

- **¿Por qué?** Una laptop de oficina, un servidor y un teléfono no necesitan las mismas aplicaciones.
- **¿Para qué?** Una **distribución** reúne el núcleo con herramientas, paquetes, instalación y actualizaciones. El **escritorio** es la parte visual: ventanas, menús y paneles. Una distribución puede ofrecer varios escritorios o funcionar sin uno.
- **¿Cómo?** Compara la tabla. Busca qué problema resuelve cada sistema y no te guíes solo por su aspecto.
- **¿Cuándo usarlo?** Cuando quieras escoger un sistema, seguir un tutorial o averiguar si un programa es compatible.

![Maqueta didáctica: el menú pertenece al escritorio; la información del sistema distingue la distribución y el núcleo.](../assets/01-pantalla.svg)

| Sistema o familia | Cómo se relaciona con Linux | Primer uso razonable |
|---|---|---|
| **Debian GNU/Linux** | Distribución comunitaria que reúne el núcleo Linux y herramientas del sistema. | Aprender administración o montar un servidor de práctica. También tiene escritorio. |
| **Ubuntu Desktop** | Distribución basada en Debian, con instalador y entorno de escritorio. | Probar un escritorio de uso general. |
| **AnduinOS** | Distribución basada en Ubuntu, con una interfaz pensada para una transición familiar. | Comparar su experiencia de escritorio con Ubuntu. |
| **Kali Linux** | Distribución basada en Debian orientada a auditoría de seguridad autorizada. | Conocer para qué existe; no es la recomendación para un primer escritorio. |
| **Android** | Sistema para móviles con un núcleo basado en Linux y su propia plataforma de aplicaciones. | Reconocer Linux en el teléfono. No des por hecho que ejecuta programas de Ubuntu. |

**Práctica sin instalar.** Imagina que alguien usa un teléfono Android y otra persona una laptop con Ubuntu. ¿Qué tienen en común? ¿Por qué no basta ese dato para saber si pueden ejecutar la misma aplicación? **Comprueba:** ambos se apoyan en un núcleo de la familia Linux; el entorno de aplicaciones es distinto.

[Debian: qué es](https://www.debian.org/intro/about) · [Ubuntu Desktop](https://ubuntu.com/desktop) · [AnduinOS: documentación](https://docs.anduinos.com/) · [Kali: qué es](https://www.kali.org/docs/introduction/what-is-kali-linux/) · [Kali: a quién se dirige](https://www.kali.org/docs/introduction/should-i-use-kali-linux/) · [AOSP: núcleo de Android](https://source.android.com/docs/core/architecture/kernel)
