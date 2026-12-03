# Modelos densos, MoE y motores de inferencia

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Explicar parámetros activos y totales; distinguir modelo y motor; diseñar una comparación reproducible.

## Desarrollo
En un transformer denso las capas feed-forward densas se aplican a cada token. En MoE disperso un router selecciona expertos y combina sus salidas ponderadas. Los expertos son redes aprendidas, no especialistas etiquetados necesariamente por disciplina. La atención y otros componentes pueden seguir siendo compartidos.

```mermaid
flowchart LR
 T[Token] --> R[Router]
 R --> E1[Experto 1]
 R --> E3[Experto 3]
 E1 --> S[Combinación ponderada]
 E3 --> S
```

DeepSeek-V3: 671B totales, 37B activos; Qwen3-30B-A3B: 30,5B y 3,3B según fichas referenciadas en bitácora. Los pesos no activos deben estar disponibles para futuros tokens. Menos parámetros activos no garantiza menor RAM ni menor latencia: influyen transferencia, ancho de banda, caché y hardware.

Ollama gestiona modelos y expone inferencia por API. Colibrì se orienta a inferencia jerárquica GPU/RAM/NVMe, incluso CPU según su desarrollador. Declara 8 GB RAM mínimos y 22 GB de disco para su modelo menor; no garantiza ejecución satisfactoria en EC2. Licencia del motor y del modelo son independientes.

## Ejemplo cuantitativo
Un MoE hipotético de 30B a 4 bits requiere 15 GB decimales solo para pesos ideales; si activa 3B por token, ello no convierte su almacenamiento en 1,5 GB. Explicar por qué.

## Práctica propuesta
En el laboratorio existente, usar Qwen2.5:1.5b como referencia densa. Ejecutar el mismo conjunto de 10 solicitudes sintéticas de tickets, con contexto y configuración constantes. Registrar versión, hardware, tamaño de archivo, RAM pico, latencia inicial, tokens/s, exactitud y JSON válido. Repetir tres veces y distinguir arranque frío y caliente. Solo comparar MoE/Colibrì tras comprobar requisitos; no descargar modelos grandes obligatoriamente.
Plantilla: modelo | motor | cuantización | RAM pico | TTFT | tokens/s | aciertos | errores. No hay resultados medidos.

## Preguntas y pauta
- ¿Qué selecciona el router? Subconjunto de expertos por token.
- ¿Qué diferencia existe entre motor y modelo? Software de ejecución frente a arquitectura/pesos.
- ¿Por qué no basta medir tokens/s? Debe considerar calidad, memoria y latencia.

## Referencias
- [DeepSeek-V3](https://arxiv.org/abs/2412.19437)
- [Qwen3-30B-A3B](https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507)
- [Colibrì](https://github.com/JustVugg/colibri)
- [Ollama](https://docs.ollama.com/)
