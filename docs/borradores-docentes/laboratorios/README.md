# Laboratorios piloto v0.1
Material experimental, no guía validada. Dataset 108 casos sintéticos (72 entrenamiento, 18 validación, 18 prueba), separación por familia de frase; variantes muy similares, no evidencia de generalización real. Categorías acceso/servicio/otro son etiquetas pedagógicas, no contrato SIGS verificado. No enviar a API sin mapeo.
- [Dataset](tickets.jsonl)
- [NB01 cuantización](NB01_cuantizacion.ipynb): variantes Ollama, no conversión propia.
- [NB02 LoRA](NB02_lora.ipynb): adaptación supervisada en GPU, no QLoRA todavía.
- [Evaluador](evaluacion.py): exactitud conjunta, categoría, prioridad, JSON válido y macro-F1.
- [Guardrails](guardrails.py): simulación de autorización por propietario.
- [Pruebas](test_laboratorios.py): ejecutar desde esta carpeta con python -m unittest -v.
Los notebooks no tienen salidas ni resultados inventados. Ejecutar pilotos antes de asignar a estudiantes. No modifica infraestructura, programa ni Semana 0.

## Segunda iteración
- [NB03 QLoRA](NB03_qlora.ipynb): base NF4 y adaptadores.
- [NB04 cuantización propia](NB04_cuantizacion_propia.ipynb): importación y conversión Ollama.
- [Guía autónoma borrador](guia-autonoma-borrador.md).
Todos pendientes de ejecución piloto.
