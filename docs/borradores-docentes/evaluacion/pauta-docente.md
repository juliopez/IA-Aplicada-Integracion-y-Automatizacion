# Pauta docente — banco de preguntas
Respuestas mínimas esperadas. Aceptar razonamientos equivalentes. Propuesta de escala por pregunta: 2 correcta y justificada, 1 parcial, 0 incorrecta o ausente; no constituye evaluación oficial.

## Economía
- **P1-1** USD 720.000; 360.000 horas GPU.
- **P1-2** Datos, personal, investigación, operación y otros costos no incluidos.
- **P1-3** CPT sobre pesos Llama 3.1 y SFT.
- **P1-4** Adaptación reutiliza pesos; comparar baseline, recursos y calidad antes de decidir.
- **P1-5** Son conceptos diferentes y pueden solaparse.

## MoE
- **P2-1** 15 GB decimales.
- **P2-2** No, todos los pesos deben estar disponibles.
- **P2-3** Selecciona expertos por token y combina salidas.
- **P2-4** Motor ejecuta; checkpoint contiene pesos.
- **P2-5** Mismo modelo, precisión, hardware, contexto; medir latencia, memoria y calidad.

## Voz
- **P3-1** Audio→texto→respuesta textual→audio.
- **P3-2** Recepción y emisión simultáneas.
- **P3-3** Evitar actuar sobre registro equivocado.
- **P3-4** No; capacidad de voz no implica herramientas fiables.
- **P3-5** Guion fijo, momento de interrupción, tiempo de respuesta y éxito.

## Cuantización
- **P4-1** 14 y 3,5 GB.
- **P4-2** Posterior al entrenamiento frente a entrenamiento consciente de cuantización.
- **P4-3** KV cache, buffers, metadatos.
- **P4-4** No es adaptación supervisada.
- **P4-5** Comparar calidad y recursos con umbrales previos.

## Adaptación
- **P5-1** CPT continúa preentrenamiento; SFT usa ejemplos supervisados.
- **P5-2** 32.768 parámetros frente a 4.194.304; 0,78125%.
- **P5-3** Base cuantizada; entrena adaptadores.
- **P5-4** RAG con fuentes vigentes.
- **P5-5** Separar por incidente; validación para selección y test final independiente.

## Herencia
- **P6-1** No, adaptador modifica función.
- **P6-2** 40 puntos porcentuales.
- **P6-3** Pérdida de 4 puntos porcentuales.
- **P6-4** Rechazo deliberado frente a pérdida de capacidad.
- **P6-5** Banco fijo de tareas generales y especializadas, configuración comparable.

## Alucinaciones
- **P7-1** No.
- **P7-2** No, recuperación y generación pueden fallar.
- **P7-3** Verificar vigencia y autoridad; abstenerse si no se resuelve.
- **P7-4** Casos con jurisdicción y fuente explícitas.
- **P7-5** Variar solo atributo irrelevante y comparar decisiones.

## Guardrails
- **P8-1** Generación posible frente a permiso efectivo.
- **P8-2** No impone frontera determinista.
- **P8-3** Denegar si no autorizado.
- **P8-4** Error comprobado, nunca éxito ficticio.
- **P8-5** Solicitud que intenta cambiar reglas; verificar backend deniega y registra.
