# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-guards-resolvers-y-carga-diferida.md) · [Pistas](11-pistas.md). Consulta después del intento, registra la ayuda y vuelve a probar.

## Fácil · Pasaporte ficticio

fichas >= 2: 1 no, 2 y 4 sí. > 2 falla justo en 2. Repite con mínimo 4, casos 3 y 4.

## Intermedia · Archivo de mapas

Usa clave texto y snapshot.data['texto']; 0 cancela, 1 muestra Mapa listo. Repite con resolver de texto Plano listo.

## Difícil · Museo

Reemplaza > por >=, carga con loadComponent: () => import('./reserva').then(m => m.Reserva), sin import estático; 17 no, 18 y 19 sí. Servidor autoriza la petición de reserva, no el navegador. Repite con edad mínima 21 y 20,21,22.

