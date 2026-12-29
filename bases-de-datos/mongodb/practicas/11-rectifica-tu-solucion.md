# 11 · Rectifica tu solución

[Regresa al enunciado](../capitulos/11-conecta-una-aplicacion-y-distingue-resultados.md)

Expectativas razonadas, no salidas del motor.

## Fácil

Selecciona client["aula_lab"]["libros11F"] y cambia _id a 4, 5 y 6. Espera 0, 8, No encontrado. Si 4 aparece ausente, revisa que comparas doc con None, no unidades con cero; reintenta con 5.

## Intermedia

Para la colección libros11I espera 3, 0, No encontrado, Consulta no disponible. El cuarto caso no devuelve diccionario. Si declaras disponible tras ping, falta confirmar la lectura; puedes conservar etiquetas equivalentes que separen el fallo. Reintenta 13 y el fallo de lectura.

## Difícil

Usa el bloque completo del ejemplo cambiando solo colección a libros11D y el ID en cada intento; espera 0, 7, No encontrado y Consulta no disponible. Un cero predeterminado oculta ausencia (23); capturar error como ausencia oculta indisponibilidad. Comprueba los cuatro y vuelve a probar 22 y un caso de error.

## Recuperación después del intervalo

24 h: 0 y ausencia. 7 días: 9 y consulta no disponible; ping no acredita lectura. 30 días: 51 y 53 permiten detectar confusión; una excepción añade distinción de indisponibilidad.

## Contraprueba de diseño

[Verificador de diseño compartido 11–12](verificar_11_12.py): 19 aserciones reproducibles en Python, sin motor.

Modelo de clasificación sin controlador: documento existente con unidades 0, otro con 7, None y excepción conceptual. Variante que sustituye None por 0 confunde 21/23; variante que convierte error en ausencia confunde 23/fallo. La restauración conserva estados; el motor y el driver no se ejecutaron.

[Regresa al enunciado](../capitulos/11-conecta-una-aplicacion-y-distingue-resultados.md)
