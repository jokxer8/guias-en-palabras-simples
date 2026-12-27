# Rectifica tu solución · Capítulo 11

[← Capítulo](../capitulos/11-guarda-datos-en-json.md) · [Pistas](11-pistas.md)

Consulta después de intentar el reto. No se exige copiar este código: compara las reglas, las pruebas y la explicación. Si cambias un dato, anticipa primero el resultado y vuelve a probar.

## Fácil · Guarda un catálogo

~~~python
import json
salas = [{'nombre': 'Norte', 'sillas': 6}, {'nombre': 'Sur', 'sillas': 4}]
with open('salas.json', 'x', encoding='utf-8') as archivo:
    json.dump(salas, archivo, ensure_ascii=False, indent=2)
with open('salas.json', 'r', encoding='utf-8') as archivo:
    datos = json.load(archivo)
print(len(datos))
~~~

**Comparación:** 2 registros; repetir sin cambiar archivo genera FileExistsError y conserva la copia.

## Intermedia · Distingue documentos

~~~python
import json
try:
    with open('inventario.json', 'r', encoding='utf-8') as archivo:
        datos = json.load(archivo)
    if isinstance(datos, list):
        print('Registros:', len(datos))
    else:
        print('Tipo incorrecto')
except json.JSONDecodeError:
    print('JSON inválido')
except FileNotFoundError:
    print('Archivo ausente')
~~~

**Comparación:** Registros: 2; Registros: 0; Tipo incorrecto; JSON inválido; Archivo ausente.

## Difícil · Valida la estructura de un informe

~~~python
import json
try:
    with open('informe.json', 'r', encoding='utf-8') as archivo:
        datos = json.load(archivo)
    if isinstance(datos, list):
        validos = 0
        invalidos = 0
        for registro in datos:
            if isinstance(registro, dict) and 'producto' in registro:
                validos += 1
            else:
                invalidos += 1
        print(validos, invalidos)
    else:
        print('Tipo incorrecto')
except json.JSONDecodeError:
    print('JSON inválido')
except FileNotFoundError:
    print('Archivo ausente')
~~~

**Comparación:** 2 2; lista vacía 0 0; objeto: Tipo incorrecto; incompleto: JSON inválido. No comprueba el contenido de producto.

Si el resultado difiere, revisa qué paso no satisface el criterio y prueba nuevamente con los mismos datos. Una alternativa es válida si respeta los mismos casos, límites y restricciones.

**Verificación (27/12/2026):** 12 comprobaciones de proceso correctas en Linux con Python 3.12.16; otras variantes y pedagogía pendientes.


**Comprobación para repetir sin ayuda:** Un objeto con campos producto no es una lista de registros; un JSON roto no debe convertirse en lista vacía automáticamente. En otra copia contrasta [] y ["Lápiz", {"producto": "Regla"}] con el criterio de estructura.
