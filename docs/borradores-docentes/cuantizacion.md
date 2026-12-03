# Cuantización de modelos

**Borrador docente v0.1 — 3 diciembre 2026.** Sin asignación semanal definitiva. Base: [bitácora conceptual y auditoría](../bitacora-conceptual-ia-aplicada.md). Referencias heredadas de la auditoría, no revalidadas en esta edición; actividades propuestas, no resultados experimentales.

## Objetivos de aprendizaje
Calcular tamaños ideales; distinguir PTQ y QAT; diseñar evaluación de calidad y recursos.

## Desarrollo
Cuantizar aproxima valores mediante representaciones de menor precisión. Una aproximación uniforme ilustrativa es q = round(w/s)+z y reconstrucción w' = s(q-z), con escala s y punto cero z; los formatos reales pueden usar bloques y precisiones mixtas. PTQ se aplica después del entrenamiento; QAT incorpora efectos de cuantización durante entrenamiento. No confundir con fine-tuning de tareas.

| 7B parámetros | Bytes por peso ideales | GB decimales |
|---|---:|---:|
| FP32 | 4 | 28 |
| FP16 | 2 | 14 |
| INT8 | 1 | 7 |
| INT4 | 0,5 | 3,5 |

Archivos reales incluyen escalas y metadatos; RAM añade KV cache y buffers. Cuantizar puede necesitar más memoria temporal que ejecutar el resultado. Menor precisión puede degradar exactitud, especialmente instrucciones y salidas estructuradas.

## Ejercicio
Para 1,5B calcular FP16 (3 GB) e INT4 (0,75 GB). Comparar con 8 GiB de RAM del laboratorio sin afirmar que cabe toda ejecución. Explicar GB frente a GiB.

## Laboratorio propuesto, no validado
Seleccionar modelo pequeño compatible y licencia adecuada. Conservar versión original y medir baseline. Ejemplo orientativo de Modelfile: `FROM ./modelo-original` (directorio Safetensors compatible). Comandos a validar:
```bash
ollama create mi-modelo-q4 -q Q4_K_M -f Modelfile
ollama run mi-modelo-q4
```
Para otros niveles consultar llama.cpp y soporte de arquitectura. No sobrescribir modelo base. Medir tamaño, RAM pico, TTFT, tokens/s y clasificación de tickets en un conjunto fijo. Registrar errores de importación y no presentar resultados ficticios como evidencia. Si no hay memoria suficiente, comparar variantes preexistentes con procedencia común.

## Preguntas y pauta
- ¿INT4 garantiza cuatro veces menos RAM que FP16? No, solo relación ideal de pesos.
- ¿Cuantizar enseña una tarea? No necesariamente.
- ¿Cómo elegir versión? Umbral de calidad y recursos, no solo tamaño.

## Referencias
- [Ollama import](https://docs.ollama.com/import)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
