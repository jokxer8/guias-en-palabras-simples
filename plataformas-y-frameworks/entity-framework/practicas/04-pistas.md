# 04 · Pistas progresivas

[Capítulo](../capitulos/04-define-reglas-con-fluent-api.md) · [Rectificación](04-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Luz

<details>
<summary>Pista 1</summary>

IsRequired rechaza null; HasMaxLength establece máximo.

</details>

<details>
<summary>Pista 2</summary>

Luz, Luces y null: qué dimensiones de regla examina cada uno?

</details>

<details>
<summary>Pista 3</summary>

Tabla valor, longitud, válida/errónea.

</details>

<details>
<summary>Pista 4</summary>

Property(e=>e.Nombre).IsRequired().HasMaxLength(4); prueba los tres.

</details>

## Intermedia · Equipo

<details>
<summary>Pista 1</summary>

El límite 5 incluye exactamente cinco.

</details>

<details>
<summary>Pista 2</summary>

AB123 tiene cuántos caracteres? ABC123?

</details>

<details>
<summary>Pista 3</summary>

Registra válida, excede, falta; retira inválidos antes de SaveChanges.

</details>

<details>
<summary>Pista 4</summary>

Configura Codigo requerido y max 5; usa validación del ejemplo y guarda solo AB123.

</details>

## Difícil · Código

<details>
<summary>Pista 1</summary>

Propiedad asignable en memoria no significa válida para persistencia.

</details>

<details>
<summary>Pista 2</summary>

AB1,ABC1,null corresponden a límite exacto, exceso, ausencia.

</details>

<details>
<summary>Pista 3</summary>

Valida entidad y distingue inspección de regla vs lectura posterior.

</details>

<details>
<summary>Pista 4</summary>

Regla requerido, máximo 3; retira inválidos, guarda AB1, consulta después.

</details>
