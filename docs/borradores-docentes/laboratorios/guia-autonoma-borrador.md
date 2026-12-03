# Guía práctica autónoma — borrador
## Preparación
Completar Semana 0. Clonar repositorio y entrar a docs/borradores-docentes/laboratorios. Para EC2 usar entorno virtual Python y Jupyter mediante túnel SSH, sin exponer puertos. Para Colab abrir NB02 o NB03 y subir tickets.jsonl y evaluacion.py al directorio de trabajo.
## Ruta de trabajo
| Recurso | Entorno | Evidencia esperada |
|---|---|---|
| NB01 | EC2 Ollama | Tabla Q4/Q8 y configuración |
| NB04 | EC2 Ollama | Importación original, creación Q4/Q8 y tamaños |
| NB02 | Colab GPU | Adaptador LoRA y métricas base/adaptado |
| NB03 | Colab GPU | Adaptador QLoRA y métricas base/adaptado |
| guardrails.py | Python local | Pruebas positivas y negativas |
## Pasos
1. Registrar versiones, RAM/VRAM y espacio. No descargar si insuficiente.
2. Leer dataset y política de etiquetas; mantener test separado.
3. Ejecutar celdas en orden; conservar errores y detener ante fallos.
4. Guardar métricas y configuración, no secretos ni datos reales.
5. Comparar resultados con baseline; explicar límites y diferencias de hardware.
6. Entregar notebook con salidas reales, tabla comparativa y reflexión.
## Criterio de cierre
No acreditar ejecución por código solamente. Esta guía es borrador; los comandos y requisitos requieren piloto docente. No conectar etiquetas sintéticas a SIGS sin mapeo.
