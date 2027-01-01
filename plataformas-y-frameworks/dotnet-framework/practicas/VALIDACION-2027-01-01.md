# Evidencia técnica · 1 de enero de 2027

[Capítulo 17](../capitulos/17-practicas-faciles.md) · [Capítulo 18](../capitulos/18-practicas-intermedias.md)

**Alcance:** revisión documental y 28 aserciones de un modelo independiente en Python 3; no se ejecutó C#, .NET Framework, ADO.NET, SQL, ZIP ni la configuración regional de Windows. No se instalaron herramientas. Los resultados de la guía son razonados y quedan pendientes las pruebas específicas de Windows y el aprendizaje observado por estudiantes.

En un entorno aislado, desde esta carpeta:

~~~sh
python3 -B verificar_modelo_17_18.py
~~~

Resultado: 28 aserciones completadas sin fallo. El modelo contrasta los datos publicados: destino distinto a pesar de compartir lenguaje, tres fases de error y caso correcto, formatos de precio y recorte de extremos, igualdad y empate en un filtro, conjunto vacío, copia con mismo nombre y contenido diferente, dos fuentes de precios, cero válido, ausencia y cantidad negativa. El criterio erróneo de lenguaje único, eliminación indiscriminada de espacios, filtro estricto, orden sin desempate, precio fijo y ausencia convertida en cero no satisfacen la regla; la versión correcta sí lo hace.

Este modelo comprueba las decisiones y cálculos propuestos. No certifica que una aplicación .NET Framework compile, se ejecute o persista datos. Los retos se resolvieron sobre los enunciados antes de cotejar sus claves; ambos diagramas se renderizaron a 380 px y las etiquetas resultaron legibles.
