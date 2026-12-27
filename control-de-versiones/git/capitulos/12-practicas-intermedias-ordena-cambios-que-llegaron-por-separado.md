# 12 · Prácticas intermedias: ordena cambios que llegaron por separado

[Anterior](11-practicas-faciles-reconoce-que-guardo-git.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](13-practicas-dificiles-recupera-y-entrega-una-revision.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras ramas, fusión y comprobación de copia.

Aportes paralelos conservan registros distintos; comparar contenido y referencia responde preguntas diferentes.

**Predice antes de comprobar:** Predice qué aporte falta antes de integrar la segunda rama.

Dos personas propusieron cambios útiles para una actividad. Uno ajusta el aforo; el otro añade un contacto. La entrega necesita ambos y debe mostrar de dónde llegó cada uno.

Recupera ramas (04), integración (05) y comprobación remota (07–08). Una rama puede tener registros no presentes en la otra. El historial muestra dónde llegaron ambas aportaciones y la lista final permite comprobar el contenido; una de las pruebas no sustituye a la otra.

## ¿Por qué?

Copiar dos archivos a mano puede perder cambios que no sospechabas ni dejar claro cómo se incorporaron.

## ¿Para qué?

Integrar ramas independientes conservando sus registros y comprobar qué versión llegó a un remoto local.

## ¿Cómo?

Trabaja con dos archivos separados, integra en `main` y compara desde una segunda copia local.

![A: Dos ramas; B: Una integración; C: Copia verificada](../assets/12-esquema.svg)

### 1. Construye dos aportes

Desde el mismo registro base crea dos ramas; cambia el aforo en una y agrega el contacto en otra.

**Cómo sabes que lo lograste:** Cada rama tiene su propio aporte y parte del mismo registro.

### 2. Integra y comprueba

Desde `main`, reúne los dos aportes y revisa el gráfico del historial.

**Cómo sabes que lo lograste:** La versión final dice `18 plazas` y contiene `Aula 2`; conserva ambos registros.

### 3. Verifica la entrega

Envía `main` a un repositorio local de práctica y consulta desde otra carpeta.

**Cómo sabes que lo lograste:** Coinciden los identificadores y las dos líneas están presentes en la segunda copia.

## ¿Cuándo usarlo?

Cuando llegan cambios parciales y necesitas entregar un estado verificable sin reescribir el historial.

**Antes de rectificar:** Antes de integrar el segundo aporte, escribe qué aportación debería seguir faltando y cómo lo notarías. Al final, indica qué prueba dejaría fuera una integración correcta que todavía no se ha enviado.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado-pistas.md) si te atoras y [Rectifica tu solución](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Un remoto actualizado no demuestra por sí solo que contenga las dos decisiones; revisa el contenido y el historial.

[Referencia técnica oficial](https://git-scm.com/docs/git-merge).

## Tres retos independientes

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Crea dos ramas de práctica desde mismo punto y anota referencias. **Aceptación:** Dibuja el registro inicial y ambas ramas; identifica a qué registro apunta cada una después de sus aportes.

### Intermedia · transfiere

Integra aportes «Sala B» y «Hora 14» tras acordar contenido. **Aceptación:** Presenta la versión integrada y comprueba los dos datos del acuerdo, además de localizar los registros de ambos aportes.

### Difícil · decide

Comprueba que un remoto privado recibió ambos aportes: hash y lectura. **Aceptación:** Compara el identificador de la copia receptora con el local y demuestra la presencia de las dos líneas acordadas.

**Diagnóstico:** Si el archivo coincide pero hash remoto no, revisa envío y referencia consultada.

[Pistas graduales](../practicas/12-pistas-3-0.md) · [Rectifica tu solución](../practicas/12-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Abre ensayo1 y ensayo2 desde A en papel; compara IDs iniciales.
- 7 días: Aporta sala C y hora 18 en ramas distintas; acuerdo conservar ambos; verifica texto.
- 30 días: Remoto de práctica tiene revisión R con ambos aportes; local L contiene ambos textos pero hash distinto; define evidencia antes de afirmar identidad.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 13](13-practicas-dificiles-recupera-y-entrega-una-revision.md).
