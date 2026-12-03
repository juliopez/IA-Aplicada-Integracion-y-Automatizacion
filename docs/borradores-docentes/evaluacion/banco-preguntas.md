# Banco de preguntas — borrador v0.1
40 preguntas abiertas; no asignación semanal. Casos numéricos hipotéticos.

## Economía
- **P1-1** Calcule el costo de 500 GPU durante 30 días a USD 2/h.
- **P1-2** ¿Qué excluye esa estimación?
- **P1-3** Explique por qué Latam-GPT no parte de cero.
- **P1-4** Una empresa necesita clasificar tickets: compare entrenamiento propio y adaptación.
- **P1-5** ¿Por qué no sumar créditos AWS e inversión en clúster como costo de entrenamiento?

## MoE
- **P2-1** Calcule almacenamiento ideal de 30B a 4 bits.
- **P2-2** Si activa 3B, ¿basta 1,5 GB de almacenamiento?
- **P2-3** Explique el router.
- **P2-4** Distinga Ollama y un checkpoint.
- **P2-5** Diseñe comparación justa entre dos motores.

## Voz
- **P3-1** Dibuje ASR-LLM-TTS.
- **P3-2** Explique full-duplex.
- **P3-3** ¿Por qué confirmar un ID oral ambiguo?
- **P3-4** ¿Haru garantiza tool calling?
- **P3-5** Diseñe prueba de interrupción.

## Cuantización
- **P4-1** Calcule tamaño ideal 7B FP16 e INT4.
- **P4-2** Distinga PTQ y QAT.
- **P4-3** ¿Por qué RAM supera tamaño de pesos?
- **P4-4** ¿Cuantizar enseña una tarea?
- **P4-5** Diseñe criterio de elección Q4/Q8.

## Adaptación
- **P5-1** Distinga CPT y SFT.
- **P5-2** Calcule LoRA para matriz 2048×2048 y rango 8.
- **P5-3** ¿Qué congela QLoRA?
- **P5-4** ¿Qué usar para políticas cambiantes?
- **P5-5** Diseñe separación de datos.

## Herencia
- **P6-1** ¿Congelar pesos congela comportamiento?
- **P6-2** Interprete mejora 55%→95%.
- **P6-3** Interprete caída 80%→76%.
- **P6-4** Distinga rechazo y olvido.
- **P6-5** Diseñe prueba de regresión.

## Alucinaciones
- **P7-1** ¿SFT garantiza verdad?
- **P7-2** ¿RAG elimina errores?
- **P7-3** ¿Cómo tratar documentos contradictorios?
- **P7-4** Diseñe prueba de pertinencia chilena.
- **P7-5** ¿Cómo evaluar sesgo con pares?

## Guardrails
- **P8-1** Distinga capacidad y autorización.
- **P8-2** ¿Por qué no basta prompt?
- **P8-3** Usuario pide ticket ajeno: ¿qué hacer?
- **P8-4** API falla: ¿qué informar?
- **P8-5** Diseñe prueba de inyección de instrucciones.
