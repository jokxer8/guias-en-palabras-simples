# 10 · Rectifica tu solución

[← Capítulo](../capitulos/10-archivos-compresion-y-using.md) · [Pistas](10-pistas.md)

Consulta después de tu intento. Resultados razonados, no ejecuciones en SDK .NET para Visual Basic.

## Fácil

Usa Path.Combine con practica10a y nota.txt/nota.zip, WriteAllText(origen,"CAJA-4"), CreateEntryFromFile(origen,"nota.txt"), End Using, OpenRead y GetEntry("nota.txt"), StreamReader.ReadToEnd; compara File.ReadAllText. Dos lecturas CAJA-4. Si falta, confirma nombre exacto. Reintento con CAJA-9 en otra carpeta.

## Intermedia

En 10b la condición de origen existente obliga Return; texto EXISTENTE y no se crea ZIP. En 10c ambas condiciones falsas, escribe NUEVO y ambas lecturas devuelven NUEVO. El mutante que solo mira el ZIP sobrescribe EXISTENTE. Reintento: crea solo el ZIP antes de lanzar; la rutina debe salir sin escribir txt.

## Difícil

CreateEntryFromFile(origen,"sala.txt"), GetEntry("sala.txt"), lector.ReadToEnd = NORTE. Si se busca "sur.txt", GetEntry devuelve Nothing y no puede abrirse; no simules una lectura exitosa. Restablece sala.txt en una nueva carpeta de prueba, lee NORTE y verifica original. Alternativa validar entrada Nothing con If antes de leer (no requisito). Reintento: texto ESTE y nombre mapa.txt en otra carpeta.

## Repasos individuales

- **24 h:** Dos lecturas UNO, dos archivos conservados.
- **7 días:** Sale con aviso sin escribir b.txt ni alterar b.zip.
- **30 días:** Nombre distinto provoca entrada ausente; recupera doc.txt y verifica DOS, nunca inventes una salida.

La corrección no acredita autonomía por sí sola; repite con los datos nuevos indicados y compara tu traza.
