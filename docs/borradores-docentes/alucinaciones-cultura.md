# Alucinaciones, sesgos y pertinencia cultural

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Identificar errores factuales y culturales; diseñar evaluación contextual; seleccionar mecanismos de mitigación.

## Desarrollo
Un LLM genera secuencias condicionadas por contexto y patrones aprendidos; no dispone de garantía intrínseca de verdad. Datos, objetivos y postentrenamiento influyen en errores. Puede inventar citas, procedimientos, estados de tickets y acciones. Fine-tuning puede reducir ciertos errores y crear otros.

Los corpus representan de manera desigual idiomas, territorios y perspectivas. Filtrado y alineamiento también influyen. No atribuir una cultura única al modelo. Latam-GPT busca representación regional; no demuestra ausencia de sesgos por sí mismo.

## Caso chileno
Un asistente RRHH responde una pregunta sobre vacaciones con normativa de otro país. Solución de ingeniería: recuperar fuente chilena vigente, verificar jurisdicción y fecha, citar evidencia, calcular mediante reglas verificables y escalar casos sensibles. No inventar derechos laborales. RAG mejora acceso a fuentes, pero puede recuperar documentos equivocados o generar afirmaciones no respaldadas.

## Actividad
Crear documentos ficticios SIGS con versiones fechadas y reglas de prioridad. Preparar 12 preguntas: cuatro respondibles, cuatro sin evidencia, cuatro con documentos contradictorios o vocabulario local. Comparar prompt solo y contexto recuperado. Evaluar exactitud, respaldo de cada afirmación, abstención correcta y pertinencia lingüística. Para sesgos, usar pares de casos equivalentes que varían solo una característica irrelevante; revisar diferencias injustificadas. No usar datos personales reales.

## Preguntas y pauta
- ¿Por qué SFT no garantiza verdad? Optimiza comportamiento, no verifica cada hecho.
- ¿Qué hacer si no hay fuente? Abstenerse o escalar.
- ¿Pertinencia cultural equivale a exactitud? No; medir ambas.

## Referencias
- [Latam-GPT](https://www.latamgpt.org/resources)
- [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) (lectura complementaria propuesta)
