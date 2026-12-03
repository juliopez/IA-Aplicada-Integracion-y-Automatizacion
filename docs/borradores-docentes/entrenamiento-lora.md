# Entrenamiento, Fine-Tuning, LoRA y QLoRA

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Distinguir métodos; calcular parámetros entrenables; diseñar adaptación supervisada de tickets.

## Desarrollo
Pretraining aprende pesos desde inicialización; CPT continúa aprendizaje de un modelo existente; SFT usa ejemplos supervisados; full fine-tuning ajusta todos los pesos. Postentrenamiento abarca SFT y otros métodos de preferencias. LoRA congela W y aprende BA de rango r: W' = W + escala BA. Para W de m×n, A de r×n y B de m×r, se entrenan r(m+n) parámetros frente a mn. QLoRA usa base cuantizada congelada y adaptadores entrenables; no equivale a cuantizar para inferencia.

Ejemplo: W de 4096×4096, r=8: 65.536 parámetros adaptadores frente a 16.777.216, aproximadamente 0,39%. No extrapolar directamente a memoria total ni tiempo. Viabilidad depende de VRAM, secuencia, batch y optimizador. Colab es opción sujeta a disponibilidad; no se ha probado entrenamiento en EC2.

## Caso SIGS: diseño de dataset
Ejemplo sintético, etiquetas pedagógicas que deben mapearse al contrato real antes de integrar:
```json
{"instruction":"Clasifica el ticket","input":"No puedo entrar al sistema académico","output":{"categoria":"acceso","prioridad":"alta"}}
```
Definir criterios de prioridad, casos ambiguos, ejemplos balanceados y política de abstención. Separar train/validación/test por incidente para evitar duplicados. No incluir credenciales ni tickets reales. Evaluar baseline con prompt, luego SFT-LoRA con mismos casos de prueba; medir exactitud, macro-F1, JSON válido y regresión general.

## Práctica propuesta
Seleccionar modelo instruct pequeño y licencia; preparar dataset; ejecutar baseline; configurar PEFT/Transformers y registrar rank, tasa, pasos, semilla y hardware; entrenar en entorno GPU disponible; evaluar test una sola vez tras seleccionar configuración; guardar adaptador y metadatos; verificar compatibilidad de exportación antes de servir en Ollama. No se ha ejecutado el entrenamiento; no se promete un notebook funcional todavía.

## Preguntas y pauta
- ¿Qué congela LoRA? Pesos base, no comportamiento.
- ¿Qué técnica usar para políticas cambiantes? RAG, con fuente vigente.
- ¿Qué prueba evita afirmar mejora sin evidencia? Comparación con baseline y test independiente.

## Referencias
- [LoRA](https://arxiv.org/abs/2106.09685)
- [QLoRA](https://arxiv.org/abs/2305.14314)
- [PEFT](https://github.com/huggingface/peft)
- [Transformers](https://github.com/huggingface/transformers)
