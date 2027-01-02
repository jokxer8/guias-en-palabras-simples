# Rectifica tu solución · 19 · Prácticas avanzadas

[Regresa al enunciado](../capitulos/19-practicas-avanzadas.md) · [Pistas](19-pistas.md)

Consulta después de tu intento. Compara los criterios, corrige una decisión y repite con los datos nuevos.

## Fácil

| Ficha | Resultado | Progreso después de procesar |
|---|---|---|
| A 199 | Fuera del intervalo | 1/4 |
| B 200 | Aviso Listo | 2/4 |
| C 204 | Éxito sin aviso | 3/4 |
| D 299 | Aviso Cambio | 4/4 |

Al incluir E y F, prueba lote de seis: E 300 no autoriza aviso (5/6), F falla transporte (6/6). D es el límite válido, E el primer código fuera. El progreso indica trabajo procesado, no porcentaje de éxito. 199 no es éxito final 2xx; los estados 1xx son informativos. Una regla que comprueba solo texto acepta A y E. Cambiar a >200 rechaza B. Repite con 201/«Nuevo» y 300/«Otro»: un aviso, un código fuera del intervalo.

## Intermedia

X añade un byte 0A, Z cambia el orden, Y coincide exactamente. Obtén la huella de los bytes de referencia mediante SHA-256, luego las de cada copia: solo Y coincide en estos datos. Registra nombre, longitud y huella, conserva cada original en carpeta separada. Comparar solo nombres o longitudes no detecta Z; normalizar saltos de línea puede ocultar X. Una huella no prueba quién entregó el archivo si la referencia no es confiable. El token no va en el informe, log, repositorio ni código; se utiliza un almacén autorizado y nunca se imprime. Reintento: referencia 41 42 0A; X pasa y Y no.

## Difícil

| Ficha | Resultado |
|---|---|
| 1 | aviso A |
| 2 | éxito sin aviso |
| 3 | error HTTP 500 |
| 4 | aviso B |
| 5 | error de transporte |

Progreso 5/5 procesadas, dos avisos, un éxito vacío, dos fallos: informe parcial, no éxito integral. Un proveedor inerte devuelve el listado; la clasificación comprueba estado, contenido y ausencia de respuesta; progreso se actualiza al resolver cada ficha y la presentación almacena identidad y razón. Redacta informe nuevo y coteja sus bytes con una copia en otra carpeta. Nunca incluye token. L1 es candidata por plataforma, arquitectura y procedencia, pero falta validar contrato y dependencias en ensayo aislado; L2 arquitectura incompatible para carga directa en el proceso x64, L3 plataforma distinta. No cargar por nombre. Si ficha 4 pasa a 300, queda un aviso, un éxito vacío y tres fallos; el informe anterior dejaría de ser válido. También reintenta con cinco respuestas 204: 5/5, cero avisos y cero errores, sin inventar aviso. La comprobación es conceptual; no acredita ejecución real de Framework.

## Recuperación después del intervalo

- 24 h: 299 aviso A, 300 no aviso, 204 éxito sin aviso.
- 7 días: faltó 0A, rechaza copia; repite en destino nuevo sin alterar original.
- 30 días: rechaza ambas: x86 no carga directa en x64; procedencia sin comprobar no basta aunque coincida arquitectura.

## Contraprueba de diseño

[Modelo independiente](verificar_modelo_19.py). Aserciones sobre fichas ficticias y casos mutantes; no ejecución del entorno específico, ni prueba de permisos o aplicaciones reales.
