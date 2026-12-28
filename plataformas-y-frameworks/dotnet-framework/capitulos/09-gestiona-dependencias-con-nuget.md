# 09 · Gestiona dependencias con NuGet

[← Capítulo 08](08-intercambia-datos-json-y-xml.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 10](10-consulta-datos-con-ado-net-parametrizado.md)

Imagina que recibes una aplicación de facturación que utiliza una biblioteca que no está junto al código. No basta copiar un ejecutable de origen desconocido. Aprenderás a identificar qué dependencia necesita el proyecto, elegir una versión compatible y distinguir restaurar de actualizar. La capacidad que demostrarás es reconstruir una ficha de dependencias con una decisión verificable.

### Antes de continuar

**Requisitos:** Recupera [02](02-crea-y-ejecuta-un-proyecto-framework.md) para distinguir destino y compilación, y [08](08-intercambia-datos-json-y-xml.md) para reconocer etiquetas XML. Visual Studio y su administrador de paquetes solo si ya están autorizados. Los catálogos de esta lección son fichas ficticias en papel: no busques ni descargues paquetes con esos nombres.

**Recupera sin mirar:** Qué diferencia hay entre el programa que escribiste y una biblioteca que utiliza? Qué debe decir el destino de un proyecto clásico?

## Las piezas que vas a usar

- Un **paquete** distribuye archivos y metadatos de una biblioteca. NuGet es el gestor que consulta un origen y resuelve dependencias. Un paquete puede necesitar otro (dependencia indirecta).
- La identidad no es solo su nombre: guarda origen aprobado, identificador exacto, versión, destino compatible y estado de revisión de licencia/seguridad. Que dos orígenes tengan el mismo nombre no prueba que sean el mismo artefacto.
- Una **versión** como 1.2.0 tiene tres componentes separados por puntos; aquí solo usaremos igualdad exacta, no comparaciones alfabéticas ni rangos. No se elige la mayor por obligación.
- Un proyecto .NET Framework 4.8 puede declarar dependencias en `packages.config` (XML) o en elementos PackageReference del proyecto cuando ese tipo de proyecto lo admite. En el XML de ejemplo, <package> es una declaración, sus atributos id, version y targetFramework identifican la necesidad. Las comillas encierran cada valor, /> termina la etiqueta vacía; net48 representa el destino .NET Framework 4.8. El texto no prueba compatibilidad del paquete: consulta metadatos reales.
- **Restaurar** recupera lo declarado y sus dependencias. **Actualizar** decide una versión nueva y cambia la declaración. Un error durante restauración no autoriza cambiar versiones ni orígenes. Con PackageReference, conviene guardar también el bloqueo de dependencias cuando se configure, para reproducibilidad; no se enseña a configurarlo hoy.

## Del ejemplo a una hipótesis

**Predice primero:** Si el proyecto declara Imaginario.Formato 1.2.0, y el origen aprobado ofrece 1.2.0 y 2.0.0, cuál restaurarías? Qué harías si solo la versión mayor está disponible?

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>

Primero observa esta declaración de **lectura**, no la copies a un proyecto activo.

~~~xml
<packages>
  <package id="Imaginario.Formato" version="1.2.0" targetFramework="net48" />
</packages>
~~~

Catálogo ficticio para comparar:

| Origen | ID | Versión | Destino compatible | Estado |
|---|---|---|---|---|
| Aprobado | Imaginario.Formato | 1.2.0 | net48 | revisado |
| Aprobado | Imaginario.Formato | 2.0.0 | net8.0 | revisado |
| Desconocido | Imaginario.Formato | 1.2.0 | net48 | sin revisar |

La primera fila es la única que cumple simultáneamente. Con la segunda no respetamos versión ni destino; con la tercera no respetamos origen. Retira mentalmente la primera fila: el resultado correcto es informar bloqueo, no aceptar la tercera. Así comprobamos una regla incompleta que solo mira el ID.

En un proyecto de práctica existente y autorizado, abre el Explorador de soluciones, clic en el proyecto → Administrar paquetes NuGet. Revisa instalados, versión, origen configurado y compatibilidad (no selecciones Instalar ni Actualizar). Si el paquete aprobado ya está declarado y hay autorización para descargar sus versiones exactas, la restauración de paquetes de Visual Studio es la acción apropiada; después recompila y registra versión, origen, licencias y avisos. Si no hay acceso, revisa la declaración sin tocar el proyecto. No confundas un resultado de búsqueda con una comprobación de integridad.

![Declara versión → Verifica origen y destino → Restaura o detén](../assets/mapa-09.svg)

</details>

### ¿Cuándo usarlo?

Para mantener una app clásica y reconstruir un entorno reproducible. No añadas bibliotecas por moda si la plataforma ya aporta la función; no cambies origen ni versión para ocultar un fallo de restauración.

### Prácticas independientes

Resuelve cada caso por separado, con datos ficticios. Antes de abrir las pistas registra hipótesis y prueba. Si no cuentas con el entorno autorizado, entrega tu traza razonada y marca ejecución pendiente.

#### 1 · Fácil — Restauración

Una ficha declara Taller.Listas 3.1.0, net48, origen A. Hay A/3.1.0/net48 revisado, A/3.2.0/net48 revisado y B/3.1.0/net48 sin revisar. Elige una fila; después repite retirando la primera.

**Aceptación:** Dos decisiones justificadas por identidad, versión, origen y estado; no descarga.

#### 2 · Intermedia — Compatibilidad

Otro proyecto declara Aula.Fichas 4.0.0/net48, origen A. A ofrece 4.0.0/net8.0 revisado, 3.5.0/net48 revisado, 4.0.0/net48 sin revisión de licencia y seguridad. Qué necesitas confirmar antes de restaurar?

**Aceptación:** Entrega matriz de las tres filas; ninguna se considera aprobada hasta confirmar todos los requisitos.

#### 3 · Difícil — Dependencia indirecta

Proyecto net48 declara Ficha.Editor 1.0.0 desde A aprobado; requiere Ficha.Base 2.1.0. A ofrece Editor 1.0.0 revisado y Base 2.0.0 revisado; B ofrece Base 2.1.0 sin revisar. Diagnostica por qué falla la restauración y escribe qué evidencia pedirías.

**Aceptación:** Traza directa/indirecta, respeto de versión y origen, decisión sin modificar el proyecto; caso adicional donde A añade Base 2.1.0 revisado.

### Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa (no es una nota):** 0 todavía no resuelvo; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explico y adapto. Anota aparte entorno y ayuda utilizada. Si una herramienta falta, la ejecución queda pendiente; vuelve a resolver un caso distinto antes de afirmar autonomía.

- **24 h:** Declara Borrador.Indice 1.0.0 desde A/net48; A tiene 1.0.0 y 1.1.0 compatibles y revisados. Decide restauración.
- **7 días:** Compara una declaración XML con id Libro.Datos, version 2.0.0 y targetFramework net48 con un catálogo A: 2.0.0/net8.0 y 1.9.0/net48. Explica qué dato no coincide en cada fila.
- **30 días:** Un compañero te entrega solo ejecutable de una app, sin declaración, y afirma que repetir la compilación funcionará. Qué evidencia exigirías para reconstruir el entorno si falta la dependencia?

- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-09).
- El repaso acumulativo del próximo módulo empezará al concluir sus capítulos y evaluación, no hoy. Consulta el [Plan Maestro](../PLAN-MAESTRO.md).

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Verificación:** revisión documental y razonamiento de casos; ejecución en Windows/entorno específico pendiente. Los resultados son modelos esperados, no observaciones de estudiantes. Revisión pedagógica real pendiente.

Fuentes: [Administrar paquetes](https://learn.microsoft.com/en-us/nuget/consume-packages/install-use-packages-visual-studio) · [Restaurar paquetes](https://learn.microsoft.com/en-us/nuget/consume-packages/package-restore).

[← Capítulo 08](08-intercambia-datos-json-y-xml.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente · 10](10-consulta-datos-con-ado-net-parametrizado.md)
