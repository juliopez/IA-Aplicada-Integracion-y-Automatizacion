# Modelos de voz y comunicación full-duplex

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Diferenciar cascada ASR-LLM-TTS y voz full-duplex; reconocer restricciones de despliegue y seguridad.

## Desarrollo
ASR transforma audio en texto, el LLM procesa texto y TTS sintetiza voz. Una cascada puede transmitir resultados parciales, pero requiere coordinar turnos e interrupciones. Full-duplex permite recibir y emitir audio simultáneamente; no implica comprensión perfecta ni autorización de acciones.

Según auditoría de la bitácora, Haru-4B utiliza backbone Qwen3.5-4B, codec VibeVoice, 24 kHz y 7,5 Hz, licencia Apache 2.0, nueve idiomas y alternativas NVIDIA, MLX y vLLM-Omni. Checkpoint BF16 alrededor de 10,5–10,6 GB; guía NVIDIA aproximadamente 12 GB VRAM. Es modelo base de investigación. No se ha validado soporte Ollama, tool calling ni tiempo real en EC2; no exigirlo al estudiante.

## Caso SIGS
Usuario: «¿Está resuelto mi ticket 17?». El audio debe convertirse en intención y argumento verificable; el agente consulta API de mesa de ayuda y solo comunica el estado devuelto. Si el número es ambiguo, solicita confirmación. Una solicitud oral de desbloqueo no constituye autenticación.

```mermaid
flowchart LR
 A[Audio] --> V[Interfaz de voz]
 V --> G[Agente]
 G --> P[Validación de identidad y permisos]
 P --> API[API SIGS]
 API --> G
 G --> V
```

## Actividad de diseño
Diseñar dos arquitecturas (cascada y full-duplex) con puntos de interrupción, confirmación y auditoría. Usar audio ficticio o guiones, no voces de terceros sin consentimiento. Definir métricas: latencia hasta respuesta audible, errores de transcripción de IDs, éxito de interrupción, exactitud de acción y operaciones no autorizadas. Si existe hardware compatible, piloto opcional; no se ha ejecutado.

## Preguntas y pauta
- ¿Full-duplex equivale a tool calling? No; son capacidades distintas.
- ¿Por qué confirmar IDs? Error acústico puede seleccionar otro registro.
- ¿Qué se registra? Identificador, intención, decisión y resultado, minimizando datos personales.

## Referencias
- [Haru repositorio](https://github.com/higurashi-ai/Haru)
- [Ficha Haru](https://huggingface.co/higurashi-ai/Haru-4B)
