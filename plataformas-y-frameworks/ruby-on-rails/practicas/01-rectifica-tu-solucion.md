# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-que-es-rails-y-la-web.md) · [Pistas](01-pistas.md)

Consulta después del intento. Estos resultados son razonados, no pruebas del framework.

## Fácil · Librería

El navegador pide y dibuja; el servidor recibe y responde; Ruby es el lenguaje; Rails organiza la aplicación que se escribe en Ruby; HTML marca el párrafo. Un cartel fijo no exige un framework. Si confundiste Rails con el servidor, separa la organización del programa que escucha peticiones y compara una página HTML estática con otra que calcula disponibilidad. Reintenta con una pantalla que muestra el tiempo de lectura de un libro.

## Intermedia · Huerto

En el modelo hay ocho plazas; 8−3=5 el primer día y 8−8=0 el segundo. El controlador recibe cada número y la vista muestra «5 libres» o «0 libres». La respuesta de /huerto es 200 en los dos casos. CSS modifica solo apariencia. Si una cifra fija acertó el primer día, el caso lleno demuestra el error; sustituye la cifra por el dato recibido. Repite con capacidad 7 y ocupaciones 2 y 7.

## Difícil · Exposición

El modelo y controlador entregan correctamente 5 y 0; el defecto queda en la vista, que escribe 5 fijo. Reemplaza ese texto por el número entregado. Con /exposicion comparte sus datos correctos, mostrando 5 y 0 respectivamente. La petición /expo no coincide con la única ruta: su 404 no se arregla editando el HTML. No es necesario habilitar /expo; si se quiere ese alias sería una decisión nueva de rutas. Reintenta con /museo, capacidad 9, ocupadas 3 y 9, ruta inexistente /museo2. Comprueba las dos causas por separado.

Registra autonomía 0–4 y entorno por separado. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
