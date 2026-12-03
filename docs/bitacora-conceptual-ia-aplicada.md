# Bitácora conceptual de IA aplicada
**Fecha:** 3 de diciembre de 2026. **Estado:** insumo de trabajo, no programa aprobado ni material docente definitivo.

## Propósito y alcance
Conservar la discusión desde Colibrí hasta las implicaciones culturales del postentrenamiento. No fija orden didáctico, duración, evaluación ni cambios curriculares. Distingue conceptos, ejemplos hipotéticos y antecedentes pendientes de comprobación. Las referencias son puntos de partida, no una auditoría bibliográfica.

## 1. Colibrí y motores de inferencia
Colibrì se discutió como motor orientado a ejecutar modelos MoE grandes mediante administración jerárquica de memoria (GPU/VRAM, RAM y almacenamiento). La hipótesis es cargar expertos según necesidad, con compromisos de latencia y rendimiento. Ollama facilita gestión, descarga, importación, cuantización e inferencia local mediante API; no es principalmente una plataforma de entrenamiento. No se propone sustituir Ollama en el laboratorio. Verificar compatibilidad, requisitos y rendimiento real de Colibrì antes de recomendarlo; los valores comentados de 8 GB RAM y 22 GB de disco no son requisitos certificados aquí.
Referencias: https://github.com/JustVugg/colibri ; https://justvugg.github.io/colibri/ ; https://docs.ollama.com/

## 2. Modelos densos y Mixture of Experts (MoE)
En un modelo denso se emplean los bloques densos para cada token; en MoE disperso, un router selecciona un subconjunto de expertos, habitualmente en capas feed-forward, y combina sus resultados. Los expertos no equivalen necesariamente a disciplinas humanas. Parámetros totales y activos por token son magnitudes distintas: los pesos de todos los expertos deben estar disponibles en algún nivel de almacenamiento. Menor cómputo activo no implica menor memoria total ni mejor latencia automáticamente.
Ejemplos discutidos (aproximados): Mixtral 8x7B, 46,7B totales/12,9B activos; DeepSeek-V3/R1, 671B/37B; Qwen3-30B-A3B, 30,5B/3,3B. Qwen2.5:1.5b del laboratorio es denso. Contrastar fichas técnicas antes de publicar cifras.
Experimento: comparar inferencia densa y MoE en Ollama y, si resulta compatible, Colibrì; registrar RAM, VRAM, disco, tiempo al primer token, tokens/s y calidad.

## 3. Haru y modelos de voz
Se discutió Haru-4B como ejemplo de comunicación oral full-duplex (escuchar y generar voz simultáneamente), distinto de encadenar reconocimiento de voz, LLM y síntesis. Se mencionaron base Qwen3.5-4B, codec VibeVoice, 24 kHz, 7,5 frames/s, nueve idiomas incluido español, licencia Apache 2.0 y alternativas PyTorch/MLX/vLLM-Omni/speech.cpp. Todos estos detalles, incluida identidad y disponibilidad del modelo, deben contrastarse con las fuentes antes de enseñarlos. No se ha comprobado soporte Ollama ni tiempo real en EC2. Tampoco se acredita tool calling fiable.
Tamaños comentados de archivos: F16 10,56 GB; Q8 6,62; Q6 5,61; Q5 5,05; Q4 4,52. Pendientes de verificación; no equivalen a RAM de ejecución.
Posible aplicación: voz → agente Python → API PHP → MySQL. No implementada.
Referencias propuestas: https://github.com/higurashi-ai/Haru ; https://huggingface.co/higurashi-ai/Haru-4B

## 4. Cuantización accesible
Reducir precisión de representación de pesos permite disminuir almacenamiento y, según motor, memoria y cómputo. La cuantización post-entrenamiento (PTQ) no requiere necesariamente reentrenar. Existen métodos con calibración y entrenamiento consciente de cuantización (QAT). Para 7B parámetros, tamaño teórico de pesos: FP32 28 GB, FP16 14 GB, INT8 7 GB, INT4 3,5 GB (GB decimales); archivos reales incluyen metadatos, escalas y otros tensores. Inferencia añade KV cache y buffers; cuantizar también puede requerir memoria temporal.
Herramientas: llama.cpp, Ollama, bitsandbytes, GPTQModel, MLX-LM. Verificar vigencia y soporte; AutoAWQ se mencionó como discontinuado. Ejemplo a validar con modelo compatible en Safetensors FP16/FP32: Modelfile con `FROM ./modelo-original`, luego `ollama create mi-modelo-q4 -q Q4_K_M -f Modelfile` y `ollama run mi-modelo-q4`. No se ejecutó. Q8/Q6/Q4/Q2 pueden requerir llama.cpp según soporte.
Laboratorio: modelo 0,5B o 1,5B, comparar tamaños, RAM, latencia, tokens/s, exactitud, seguimiento de instrucciones y herramientas. Controlar prompts, hardware, contexto y configuración. Validar conversión en EC2 de 8 GiB.
Referencia: https://docs.ollama.com/import ; https://github.com/ggml-org/llama.cpp

## 5. Entrenamiento y adaptación
- Pretraining: aprender pesos desde inicialización; viable domésticamente para modelos pequeños, no normalmente para modelos de frontera.
- Continued pretraining: continuar aprendizaje sobre corpus nuevo.
- Full fine-tuning: ajustar todos los pesos de un modelo existente.
- LoRA: congelar pesos base W y entrenar actualización de bajo rango BA; W efectivo = W + escala × BA.
- QLoRA: base cuantizada (habitualmente 4 bits) congelada y adaptadores entrenables; no confundir con cuantización para inferencia.
- Postentrenamiento: categoría amplia que incluye ajuste supervisado y métodos de preferencias/refuerzo, entre otros.
Ejemplo hipotético: modelo 7B, adaptadores equivalentes al 0,5% de parámetros base = 35 millones entrenables; 200 veces menos parámetros entrenables que full fine-tuning, no necesariamente 200 veces menos memoria o tiempo.
Viabilidad orientativa: CPU 8–32 GB RAM para modelos pequeños y experimentos lentos; GPU 6–8 GB VRAM para modelos pequeños y configuraciones restringidas; 12–16 GB para algunos 7B con QLoRA; 24 GB amplía posibilidades. Depende de arquitectura, secuencia, batch, optimizador y software. Colab puede proporcionar GPU sujeto a cuotas. No son garantías.
Herramientas: Transformers, PEFT, Unsloth, LLaMA-Factory, Axolotl. Referencias: https://github.com/huggingface/transformers ; https://github.com/huggingface/peft ; https://github.com/unslothai/unsloth ; https://github.com/hiyouga/LLaMA-Factory ; https://github.com/axolotl-ai-cloud/axolotl ; https://arxiv.org/abs/2106.09685 ; https://arxiv.org/abs/2305.14314

## 6. Economía de la IA y barreras de entrada
Distinguir costo computacional de una ejecución, costo integral de desarrollo (datos, personal, experimentos, postentrenamiento, seguridad) y operación permanente (inferencia, disponibilidad, usuarios). Una empresa, Estado o consorcio puede entrenar a gran escala si dispone de recursos; no es exclusivo de compañías grandes.
Fórmula de alquiler: C = GPU × horas × USD/GPU-hora. Escenario hipotético: 10.000 GPU × 90 días × 24 horas × USD 3 = USD 64,8 millones; 21,6 millones de horas GPU; USD 720.000 diarios. No es un presupuesto real. Evitar doble contabilización de energía si está incluida en alquiler.
Energía hipotética: 10.000 GPU × 700 W = 7 MW; 90 días = 15,12 GWh; a USD 0,10/kWh = USD 1,512 millones, solo GPU. Equivale a 6.300 hogares-año bajo supuesto 200 kWh/mes; no es una medición chilena.
Cifras históricas verificadas en Stanford AI Index 2025, figura 1.3.24, p. 66, en millones USD ajustados por inflación, estimadas mediante alquiler de cómputo: GPT-3 4; Llama 2-70B 3; PaLM 2 29; GPT-4 79; Gemini 1.0 Ultra 192; Llama 3.1-405B 170. No presentar como costos auditados ni comparables sin revisar fuentes.
DeepSeek-V3: reporte técnico declara 2,788 millones de horas H800, tarifa supuesta USD 2/h, USD 5,576 millones para entrenamiento oficial (incluye etapas reportadas, excluye investigación y experimentos previos); 2.048 H800, 14,8 billones de tokens de preentrenamiento, 671B/37B. No equivale al costo total de crear DeepSeek.
Órdenes de magnitud conversados, no estimaciones verificadas: USD 5–50 M para proyectos grandes optimizados, 50–500 M para proyectos competitivos, 500–1.000 M o más para programas de frontera, miles de millones para ecosistemas globales. No usarlos como clasificación económica empírica.
Referencias: https://hai.stanford.edu/ai-index/2025-ai-index-report ; https://epoch.ai/ ; https://arxiv.org/abs/2412.19437

## 7. Latam-GPT: caso chileno y regional
Iniciativa coordinada por CENIA con instituciones latinoamericanas para mejorar representación lingüística y cultural. Distinguir presentación pública, liberación de pesos, modelo conversacional, API y chatbot masivo. Entrenar y operar un servicio son problemas económicos diferentes.
Registro de afirmaciones de la conversación, pendientes de comprobación documental: marzo 2025 aporte CAF USD 250.000; junio 2025 fecha inicialmente prevista; noviembre 2025 restricciones de infraestructura y aporte AWS USD 2 M en cómputo; 10 febrero 2026 presentación oficial; estado diciembre 2026 de liberación por confirmar. Se mencionaron USD 550.000 directos, presupuesto inferior a USD 4 M, infraestructura U. Tarapacá USD 5 M y comparación de USD 50 M atribuida a Rodrigo Durán. No sumar conceptos distintos. La cifra recordada por el docente de USD 1 M diarios NO está acreditada ni se puede atribuir causalmente al retraso.
Características comentadas: arquitectura Llama 3.1, 70B, corpus regional superior a 300.000 millones de tokens, texto, español y portugués, más de 60 instituciones y 15 países. Verificar cifras, modalidad, cronología, infraestructura y especialmente si parte de pesos preentrenados o inicialización aleatoria. Corrección documental: el sitio oficial de recursos confirma CPT sobre Llama 3.1 y SFT; no fue entrenamiento desde cero. Véase sección 15.
Fuentes a recuperar: CENIA, sitio oficial Latam-GPT, MinCiencia, CAF, Diario Financiero y entrevistas de febrero 2026. https://cenia.cl/ ; https://www.latamgpt.org/
Pregunta docente: ¿por qué entrenar un modelo puede costar millones mientras ejecutarlo localmente resulta accesible? La democratización del uso y adaptación no equivale a democratizar la producción de frontera.

## 8. Campo laboral y selección de técnicas
El futuro profesional puede recibir encargos de especializar, evaluar, cuantizar, desplegar e integrar modelos existentes. No todo problema requiere entrenar.
| Necesidad | Alternativa |
|---|---|
| Clasificación de tickets, formato JSON, estilo corporativo | Prompt y evaluación inicial; fine-tuning si aporta mejora |
| Políticas y normativa vigente | RAG con fuentes autorizadas y actualizadas |
| Estado de ticket o saldo | Herramienta/API con datos actuales |
| Privacidad | Despliegue privado y controles de datos |
| Memoria limitada | Cuantización |
| Automatización administrativa | n8n y reglas de negocio |
| Permisos | Backend, autenticación y autorización |
| Calidad | Benchmarking y pruebas |
Ejemplo dataset: instruction: clasifica el ticket y asigna prioridad; input: no puedo acceder al sistema académico; output: {"categoria":"acceso","prioridad":"alta"}. Etiquetas deben derivar de criterios corporativos. Construir ejemplos representativos, separar entrenamiento/validación/prueba, evitar fuga de datos y datos sensibles, medir baseline, adaptar, evaluar, exportar y desplegar. Cientos o miles de ejemplos pueden ser un punto de partida, no garantía.
Pipeline posible: Hugging Face → LoRA/QLoRA → exportación/cuantización → Ollama/API → Python/PHP/MySQL → n8n. Verificar compatibilidad de adaptadores y formato. Entrenamiento en Colab y despliegue en EC2 es una hipótesis práctica.

## 9. Herencia de capacidades y olvido catastrófico
Un modelo especializado en tickets puede conservar capacidad para cocina, historia, programación y otras tareas. No se garantiza conservación completa. LoRA congela pesos, no capacidades; con adaptador activo cambia la función del modelo. Full fine-tuning y continued pretraining modifican pesos. RAG no los modifica.
Catastrophic forgetting: pérdida de capacidades previas tras nuevo entrenamiento. Puede mitigarse mediante ajustes conservadores, datos variados y evaluación de regresión. LoRA permite recuperar el modelo base retirando el adaptador si no se fusionó destructivamente. Un mismo modelo puede servir a mesa de ayuda, contabilidad y RRHH mediante adaptadores distintos, si el motor soporta su carga.
Ejemplo hipotético de exactitud antes/después (%): tickets 55/95; programación 85/82; matemáticas 80/76; conocimiento general 90/87; instrucciones 85/83. Datos ficticios, no mediciones.

## 10. Alucinaciones, sesgos y cultura
El postentrenamiento no garantiza verdad. El modelo puede inventar hechos, referencias, procedimientos o afirmar acciones no ejecutadas. La generación probabilística no es la única causa; datos, objetivos y contexto también influyen. Fine-tuning puede reducir o aumentar errores.
El modelo hereda patrones de los corpus, selección y filtrado de datos, diseño y alineamiento: variantes lingüísticas, representación geográfica, perspectivas sociales y políticas, estereotipos, referencias normativas y conocimiento temporal. No atribuirle una cultura única ni neutralidad automática. La adaptación puede modificar sesgos sin eliminarlos.
Ejemplo chileno: asistente RRHH que mezcla legislación de Chile y otros países. RAG con normativa vigente, contexto nacional explícito, citas comprobables, reglas de cálculo verificables y revisión humana para decisiones sensibles. No basta reentrenar.
Evaluar pertinencia cultural con casos chilenos y diversidad regional; distinguir exactitud, adecuación lingüística y sesgos. Latam-GPT ofrece contexto para discutir representación regional, no prueba automática de ausencia de sesgo.

## 11. Seguridad, ámbito y autorización
Capacidad del modelo ≠ ámbito funcional de aplicación ≠ autorización del usuario. Un asistente de tickets puede saber de cocina o medicina sin que corresponda responder esas preguntas. Debe rechazar solicitudes fuera de ámbito y operaciones no autorizadas (contraseñas ajenas, eliminación masiva). El conocimiento médico no garantiza competencia clínica.
Arquitectura: solicitud → clasificación de ámbito → modelo → validación de acción y permisos → API autorizada → validación de respuesta y auditoría. Respuestas informativas pueden no necesitar API. Guardrails: instrucciones, clasificación, esquemas de entrada/salida, herramientas permitidas, validación de argumentos, permisos, confirmación humana y registros. No confiar en el prompt como frontera de seguridad; aplicar controles deterministas en backend, mínimo privilegio y pruebas de prompt injection. Confirmar ejecución por resultado de herramienta, no por declaración del LLM.

## 12. Banco de experimentos y evaluación
A. Modelo original sin restricciones específicas.
B. Modelo original con instrucciones empresariales.
C. Modelo con LoRA.
D. Modelo especializado con guardrails y controles backend.
Comparar tareas dentro/fuera de ámbito, exactitud de categoría y prioridad, JSON válido, retención general, alucinaciones, pertinencia cultural, seguridad y ejecución comprobada. Separar datos de prueba y registrar versiones, prompts, parámetros y hardware. Incluir casos adversariales, solicitudes ambiguas y operaciones no autorizadas.
Otros experimentos: cuantización, comparación MoE/denso, voz si resulta viable. No exigir hardware ni tiempo sin prueba piloto.
Infraestructura de referencia del curso: Ubuntu 24.04 LTS, EC2 t2.large (2 vCPU, 8 GiB), 99 GiB, Qwen2.5:1.5b en Ollama; caso Mesa de Ayuda Inteligente. No se ha validado entrenamiento ni conversión en esa instancia.

## 13. Principios y mensajes docentes
1. Concentración tecnológica: grandes inversiones para modelos de frontera.
2. Democratización: acceso, adaptación e integración de modelos existentes.
3. Especialización: adaptación factible para tareas empresariales.
4. Optimización: cuantización y selección de infraestructura.
5. Herencia: capacidades, sesgos y patrones culturales pueden persistir.
6. Falibilidad: especialización no elimina alucinaciones.
7. Responsabilidad profesional: evaluación, controles, autorización y validación.
Mensaje: no se pretende formar competidores de OpenAI o Google, sino profesionales capaces de implementar soluciones de ingeniería con IA. El entrenamiento determina capacidades y comportamiento; la ingeniería de software delimita acciones efectivas y autorizadas. Los tres bloques vigentes (agentes, IA local e integración, n8n) se mantienen sin cambios.
Título tentativo de introducción: Fundamentos tecnológicos, económicos y socioculturales de la inteligencia artificial aplicada.

## 14. Pendientes antes de producir material definitivo
Consultar la auditoría documental de la sección 15, que prevalece sobre las notas preliminares anteriores. Verificar únicamente los antecedentes residuales señalados allí si se necesitan para material definitivo; diseñar y ejecutar pilotos; decidir orden, profundidad y ubicación curricular posteriormente. No se han realizado experimentos. No modificar Semana 0 ni programa por esta bitácora.

## 15. Auditoría documental y económica — 3 de diciembre de 2026

Esta sección actualiza y prevalece sobre las notas preliminares de las secciones 1–7. Se verificaron documentos públicos, no facturas, ejecuciones locales ni resultados experimentales.

### Fuentes técnicas
- Colibrì: [README oficial](https://github.com/JustVugg/colibri/). Confirma inferencia jerárquica GPU/RAM/NVMe, CPU sin GPU, licencia Apache 2.0 del motor, requisitos declarados de 8 GB RAM (16 recomendados) y 22 GB libres para el modelo menor. Las licencias de los modelos son independientes. No acredita rendimiento en nuestra EC2.
- Haru: [página oficial](https://www.higurashi.ai/haru4b/), [repositorio](https://github.com/higurashi-ai/Haru), [ficha del modelo](https://huggingface.co/higurashi-ai/Haru-4B?hardware=t4), [archivos](https://huggingface.co/higurashi-ai/Haru-4B/tree/main). Confirman full-duplex, Qwen3.5-4B como backbone, VibeVoice, 24 kHz, 7,5 Hz, Apache 2.0, nueve idiomas, implementaciones NVIDIA/MLX/vLLM-Omni. El checkpoint completo contiene otros componentes además del backbone; archivo oficial BF16 de aproximadamente 10,5 GB (repositorio 10,6 GB). Guía NVIDIA indica aproximadamente 12 GB de memoria GPU. Es modelo base de investigación, no asistente fiable de instrucciones. Los tamaños GGUF comunitarios y speech.cpp no quedaron verificados; excluir de material definitivo hasta comprobarlos.
- MoE: [DeepSeek-V3](https://arxiv.org/abs/2412.19437) confirma 671B/37B; [Qwen3-30B-A3B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507?library=transformers) confirma 30,5B/3,3B. Mixtral 46,7B/12,9B aparece en fuentes secundarias; contrastar publicación primaria antes de usar la cifra. Los comandos Ollama, soporte de cuantizaciones y requisitos de entrenamiento siguen sujetos a validación práctica.

### Economía: serie homogénea para material docente
[Stanford AI Index Report 2025, figura 1.3.24, página impresa 66](https://hai.stanford.edu/assets/files/hai_ai_index_report_2025.pdf#page=67). Estimaciones Epoch AI mediante alquiler de cómputo, ajustadas por inflación; no costos contables.
| Modelo | Año | Millones USD |
|---|---:|---:|
| GPT-3 175B | 2020 | 4 |
| Llama 2-70B | 2023 | 3 |
| PaLM 2 | 2023 | 29 |
| GPT-4 | 2023 | 79 |
| Llama 3.1-405B | 2024 | 170 |
| Gemini 1.0 Ultra | 2024 | 192 |
Correcciones: 3,5→3; 28→29; 200→192. No confundir con costos de desarrollo integral ni cifras de modelos de 2026.
[DeepSeek-V3 Technical Report](https://arxiv.org/pdf/2412.19437), corroborado por [Stanford FMTI 2025](https://crfm.stanford.edu/fmti/December-2025/company-reports/DeepSeek_FinalReport_FMTI2025.html): 2.664.000 horas H800 preentrenamiento, 119.000 extensión de contexto, 5.000 postentrenamiento; total 2.788.000 × USD 2/h = USD 5.576.000. Tarifa supuesta, no factura; excluye experimentos previos e investigación. Mostrar separado de la serie Stanford por diferencias metodológicas.
Simulaciones de sección 6 recalculadas: USD 64,8 M, USD 720.000/día, 21,6 M horas GPU, 15,12 GWh, USD 1,512 M electricidad y 6.300 hogares-año bajo los supuestos indicados. Aritmética correcta. Los rangos de inversión genéricos no tienen evidencia empírica suficiente: no utilizarlos como presupuestos de referencia.

### Latam-GPT: cronología y evidencia
- [MinCiencia, 31 marzo 2025](https://www.minciencia.gob.cl/noticias/caf-firma-convenio-con-minciencia-aportara-us250000-a-latam-gpt-a-traves-de-cenia/): aporte CAF USD 250.000 para prototipo y capacitación.
- [Entrevista a Álvaro Soto, Diario Financiero, 2025](https://www.df.cl/df-lab/tech-negocios/alvaro-soto-director-del-centro-nacional-de-inteligencia-artificial): confirma retraso respecto a junio, dificultades de montaje en U. Tarapacá y USD 2 M en cómputo AWS vía Data Observatory; entrenamiento en Oregon. No equivale a transferencia de efectivo.
- [CENIA, 10 febrero 2026](https://cenia.cl/2026/02/10/latam-gpt-la-primera-ia-regional-abierta-creada-con-datos-latinoamericanos/): presentación, arquitectura 70B, corpus reunido >300.000 millones de tokens, más de 60 instituciones/15 países, reducción de 25 a 9 días respecto a pruebas iniciales (64%). Corpus reunido no equivale necesariamente a tokens efectivamente procesados.
- [Diario Financiero, febrero 2026](https://www.df.cl/df-lab/tech-empresas/esta-semana-debuta-latamgpt-el-primer-modelo-de-lenguaje-creado-en-chile): versión inicial no orientada a chatbot masivo por infraestructura; inversión U. Tarapacá cercana a USD 5 M en clúster, distinta del costo del modelo.
- [Recursos oficiales](https://www.latamgpt.org/resources) y [FAQ www](https://www.latamgpt.org/faq): anuncian LatamGPT-SFT-1.0, CPT sobre Llama 3.1 70B y SFT, descarga y Copuchat experimental. La [FAQ sin www](https://latamgpt.org/faq) todavía dice que no existe fecha confirmada de liberación. Registrar inconsistencia de versiones; no afirmar ausencia actual de chatbot ni disponibilidad operativa comprobada. No se descargaron pesos ni se probó Copuchat. La FAQ www actualiza participación a más de 65 instituciones y cerca de 200 profesionales; conservar cifras de febrero como históricas.
- NO confirmado: USD 1 M diario, USD 550.000 directos, presupuesto <USD 4 M y comparación USD 50 M. Excluir de cifras docentes hasta disponer de fuente específica. No sumar aportes, créditos y activos ni atribuir causalidad exclusiva al financiamiento.
Conclusión docente: Latam-GPT es un caso de adaptación regional mediante CPT y SFT, no de entrenamiento desde inicialización aleatoria. Permite discutir costos, infraestructura, pertinencia cultural y diferencias entre modelo y producto. No afirmar eliminación de sesgos ni superioridad general.

### Cierre de revisión
Validación documental principal completada con reservas explícitas. Las cifras no acreditadas quedan excluidas del material docente, no sustituidas por conjeturas. Quedan pendientes pilotos, comprobación de detalles secundarios y secuencia curricular. No se modifica el programa ni Semana 0.
