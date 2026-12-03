# Economía de la IA y adaptación regional

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Distinguir costos de cómputo, desarrollo y operación; interpretar estimaciones; explicar CPT y SFT en Latam-GPT.

## Desarrollo
Entrenar desde inicialización aleatoria requiere aprender los pesos; adaptar un modelo existente aprovecha una inversión previa. El costo de alquiler de cómputo se estima como N GPU × horas × tarifa. El costo integral incluye datos, personal, experimentos, evaluación y seguridad; operar un servicio añade inferencia, almacenamiento y disponibilidad. No sumar energía a una tarifa que ya la incluye.

| Modelo | Año | Millones USD estimados |
|---|---:|---:|
| GPT-3 | 2020 | 4 |
| Llama 2-70B | 2023 | 3 |
| PaLM 2 | 2023 | 29 |
| GPT-4 | 2023 | 79 |
| Llama 3.1-405B | 2024 | 170 |
| Gemini 1.0 Ultra | 2024 | 192 |

Serie histórica de Stanford AI Index 2025, figura 1.3.24, según auditoría de la bitácora; estimaciones ajustadas por inflación, no facturas. DeepSeek-V3 declara 2.664.000 horas H800 de preentrenamiento, 119.000 de extensión de contexto y 5.000 de postentrenamiento: 2.788.000 × USD 2 = USD 5.576.000. No comparar directamente sin armonizar metodología; excluye investigación previa.

### Caso Latam-GPT
Según la auditoría documental: CAF aportó USD 250.000 para prototipo y capacitación en marzo de 2025; se informó USD 2 M en cómputo AWS y una inversión universitaria cercana a USD 5 M en infraestructura, conceptos distintos. Presentación el 10 de febrero de 2026. CPT sobre Llama 3.1 70B y SFT: no entrenamiento desde cero. Corpus reunido superior a 300.000 millones de tokens no implica igual cantidad procesada. Los recursos oficiales anuncian descarga y Copuchat experimental; no se comprobó operación. No usar la cifra de USD 1 M diario: no acreditada. La pertinencia regional es un objetivo, no prueba de ausencia de sesgos.

## Actividad de cálculo (simulación)
10.000 GPU, 90 días, 3 USD/h, 700 W/GPU. Calcular horas GPU, alquiler, potencia y energía. Solución: 21,6 M horas, USD 64,8 M, 7 MW y 15,12 GWh; a 0,10 USD/kWh, USD 1,512 M solo GPU. Si se reduce a 45 días, recalcular y explicar qué costos no necesariamente disminuyen a la mitad.

## Aplicación profesional
Para SIGS, justificar si conviene prompt, RAG o adaptación de un modelo pequeño antes de financiar entrenamiento propio. Entregar matriz de alternativas, supuestos y riesgos.

## Preguntas y pauta
- ¿Por qué USD 5,576 M no es el costo integral de DeepSeek? Debe distinguir ejecución e investigación.
- ¿Por qué Latam-GPT no es preentrenamiento desde cero? Debe identificar pesos previos, CPT y SFT.
- ¿Es equivalente liberar pesos y operar un chatbot? Debe distinguir infraestructura y servicio.

## Referencias
- [Stanford AI Index 2025](https://hai.stanford.edu/ai-index/2025-ai-index-report)
- [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437)
- [Latam-GPT recursos](https://www.latamgpt.org/resources)
- [MinCiencia](https://www.minciencia.gob.cl/)
