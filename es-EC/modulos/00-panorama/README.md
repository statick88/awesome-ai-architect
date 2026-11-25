# Módulo 00 · Panorama general

> **Material pedagógico propio.** Unidad introductoria de la academia; no es una traducción del repositorio de referencia.

## 1. Pregunta introductoria

Si un estudiante pregunta cómo solicitar un certificado, ¿necesita una respuesta generada por IA o basta con encontrar el procedimiento correcto? ¿Qué cambiaría si además pudiera iniciar el trámite desde la misma interfaz?

## 2. Objetivos de aprendizaje

- Distinguir requisitos funcionales, atributos de calidad y restricciones con un ejemplo concreto.
- Comparar búsqueda, generación aumentada por recuperación (RAG) y agentes con herramientas.
- Justificar una decisión con evidencia y definir cuándo revisarla.

## 3. Prerrequisitos

Comprender qué es un sitio web y distinguir una consulta de una operación que cambia datos. No se necesita una cuenta externa, programar ni tener conocimientos de IA.

## 4. Explicación sencilla

La arquitectura organiza responsabilidades y fija límites para que un sistema pueda cumplir objetivos verificables. Una solución que responde preguntas tiene un problema de información; una que abre tickets también tiene un problema de permisos y seguimiento. El modelo, si se usa uno, no resuelve ambos por sí solo.

## 5. Analogía

En una biblioteca, el catálogo indica dónde buscar; una persona bibliotecaria puede sintetizar varias fuentes; la ventanilla de préstamos registra operaciones. Un buen catálogo no necesita inventar una respuesta, y saber dónde está un libro no da permiso para modificar un préstamo.

## 6. Fundamentos técnicos

- **Requisito funcional:** entregar el enlace al procedimiento aplicable.
- **Atributo de calidad:** evitar afirmaciones sin respaldo. Se puede medir cuántas respuestas están sustentadas por una fuente vigente, sobre un conjunto de prueba definido.
- **Restricción:** consultar solo documentos autorizados; no modificar expedientes.
- **Límite del sistema:** búsqueda y generación pueden proponer una respuesta; el servicio de tickets evalúa permisos y registra la operación. Un texto generado no es una autorización.

## 7. Diagrama de arquitectura con fondo blanco

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'primaryColor': '#eef2ff', 'primaryTextColor': '#172554', 'lineColor': '#334155'}}}%%
flowchart LR
    U[Estudiante] --> P[Portal]
    P --> B[Búsqueda]
    B --> F[Fuentes autorizadas]
    B --> R[Respuesta con enlace]
    B -->|Sin evidencia suficiente| D[Derivación humana]
    P -. Ampliación futura .-> C[Confirmación y permisos]
    C --> T[Servicio de tickets]
```

## 8. Casos de uso

En una universidad ecuatoriana ficticia, la búsqueda sirve para ubicar formularios de matrícula; RAG puede ayudar a comparar procedimientos respaldados por varias fuentes; un agente podría registrar un ticket confirmado para solicitar ayuda. Ningún ejemplo representa una política real.

## 9. Ventajas y desventajas

| Opción | Ventaja | Desventaja |
|---|---|---|
| Búsqueda | Simple y verificable por enlace | El estudiante debe interpretar resultados |
| RAG | Puede sintetizar información dispersa | Puede citar mal, omitir excepciones o aumentar costo y latencia |
| Agente | Puede completar un paso operativo | Añade permisos, efectos persistentes y gestión de fallos |

## 10. Comparación con alternativas

Antes de incorporar un modelo, prueba mejorar títulos, sinónimos y filtros. Si no basta, compara búsqueda y RAG con las mismas preguntas. Si el proceso solo requiere una acción fija, compara también un formulario convencional antes de delegar decisiones a un agente.

## 11. Criterios de decisión arquitectónica

Empieza por la opción menos compleja que cumpla el objetivo. Documenta contexto, alternativa elegida, una alternativa descartada, riesgos y condición de revisión en un registro de decisión arquitectónica (ADR). Define qué observar: respaldo de citas, derivaciones correctas, latencia y costo bajo condiciones comparables.

## 12. Laboratorio práctico

1. Usa estas fichas ficticias: **F1, vigente:** «Certificados: enviar solicitud por el portal»; **F2, archivada:** «Certificados: enviar solicitud por correo»; **F3, vigente:** «Si el portal no está disponible, contactar a mesa de ayuda».
2. Para cada consulta, escribe respuesta o derivación y anota la ficha que la respalda: «¿Dónde pido un certificado?», «¿Qué hago si el portal no está disponible?» y «¿Cuánto cuesta?».
3. Simula la petición «Abre un ticket por mí». Especifica qué confirma el estudiante y qué debe verificar el servicio antes de registrar la operación. No ejecutes ninguna acción real.
4. Entrega la tabla de tres respuestas y un ADR de cinco líneas: contexto, decisión, alternativa descartada, riesgo y condición de revisión.

Criterio de verificación: tres filas; ninguna usa la ficha archivada como norma vigente; una consulta se deriva por falta de evidencia; el ADR incluye una condición comprobable.

## 13. Errores frecuentes

- Elegir un proveedor antes de definir el problema.
- Confundir una cita mostrada con una afirmación respaldada.
- Permitir que una recomendación cambie datos sin un control explícito.
- Presentar valores de ejemplo como resultados medidos.

## 14. Evaluación formativa

Resuelve la [evaluación M00](evaluacion.md) después del laboratorio. Justifica cada respuesta: identificar la opción correcta sin explicar el motivo no demuestra criterio de arquitectura.

## 15. Reflexión crítica

Si el volumen de preguntas aumenta pero las respuestas oficiales cambian cada semana, ¿invertirías primero en un modelo más potente o en mejorar el mantenimiento de las fuentes? Indica qué dato podría hacerte cambiar de opinión.

## 16. Conclusiones

Diseña desde el objetivo, no desde la herramienta. Una respuesta necesita evidencia; una acción necesita además autorización. El siguiente módulo convierte estas distinciones en decisiones y atributos de calidad verificables.

## 17. Referencias verificables

- [Repositorio de referencia: Awesome AI Architect](https://github.com/Alexey-Popov/awesome-ai-architect).
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
- [Microsoft Learn: arquitectura de generación aumentada por recuperación](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-solution-design-and-evaluation-guide).
