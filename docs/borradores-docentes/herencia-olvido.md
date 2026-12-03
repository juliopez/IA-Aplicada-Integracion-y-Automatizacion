# Herencia de capacidades y olvido catastrófico

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Explicar conservación parcial; diseñar pruebas de regresión; distinguir adaptador de restricción funcional.

## Desarrollo
Especializar un modelo de tickets no borra automáticamente conocimientos generales. Full fine-tuning y CPT modifican pesos; LoRA conserva pesos base, pero altera la función con el adaptador activo. Retirar un adaptador independiente permite recuperar el modelo base, siempre que no se haya fusionado destructivamente. RAG no modifica pesos. El olvido catastrófico es pérdida de capacidades previas por aprendizaje posterior; puede mitigarse con ajustes conservadores, datos variados y evaluación.

| Dimensión | Original | Especializado |
|---|---:|---:|
| Tickets | 55% | 95% |
| Programación | 85% | 82% |
| Matemáticas | 80% | 76% |
| Conocimiento general | 90% | 87% |
| Instrucciones | 85% | 83% |

Datos ficticios. Ganancia tickets 40 puntos porcentuales; pérdida matemáticas 4 puntos. No representan un modelo real.

## Caso profesional
Un mismo modelo base puede servir a RRHH, contabilidad y mesa de ayuda mediante adaptadores independientes si el motor lo soporta. Un modelo de tickets puede aún responder recetas de cocina; la restricción debe implementarse en aplicación, no inferirse del entrenamiento.

## Actividad
Construir un banco fijo de 20 casos de tickets y 20 generales (matemática, programación, instrucciones). Comparar modelo base y adaptado bajo igual configuración. Registrar aciertos por dimensión, fallos y ejemplos. Definir umbrales de aceptación antes de evaluar; por ejemplo, mejora de tickets sin caída general superior a 5 puntos (criterio hipotético, no norma). Distinguir rechazo deliberado por ámbito de pérdida de capacidad.

## Preguntas y pauta
- ¿Pesos congelados implican comportamiento idéntico? No.
- ¿Qué diferencia hay entre rechazo y olvido? Restricción deliberada frente a incapacidad.
- ¿Cómo recuperar base? Retirar adaptador no fusionado.

## Referencias
- [LoRA](https://arxiv.org/abs/2106.09685)
- [QLoRA](https://arxiv.org/abs/2305.14314)
