# 09 · Rectifica tu solución

[Capítulo](../capitulos/09-gestiona-cambios-estados-y-transacciones.md) · [Pistas](09-pistas.md)

Modelos razonados; consulta después de intentar. No son registros de ejecución.

<details>
<summary>Fácil · Estados</summary>

Added, Unchanged, Modified; A=3, B=4 si confirma. Sin seguimiento la modificación no se detecta automáticamente. Repite con A=9, B=1 para observar estado y nuevo saldo.

</details>

<details>
<summary>Intermedia · Cancelación</summary>

Falso conserva 5/4, verdadero deja 3/6. Una variante que confirma siempre da 3/6 también al cancelar, aunque suma 9. Restablece la rama de Rollback; repite con A=8 B=0 traslado 1.

</details>

<details>
<summary>Difícil · Interrupción</summary>

Cancelación intermedia conserva A9/B0; confirmación completa da A5/B4. Sin transacción externa el primer guardado deja A5/B0. Restaura la transacción y verifica ambos casos; prueba adicional A=4,B=1,monto=4 para distinguir saldo 0 válido.

</details>

Registra tu autonomía y repite el nuevo caso antes de cerrar.
