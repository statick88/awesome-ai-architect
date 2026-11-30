# Módulo 04 · Fundamentos de inteligencia artificial

> **Material pedagógico propio.** Unidad puente original (Etapas B y C). El inventario curricular identifica **0 documentos fuente dedicados a fundamentos de IA**; por tanto, no es una traducción ni afirma cobertura del repositorio. Prepara vocabulario para los patrones de IA que el repositorio sí trata en módulos posteriores.
>
> **Trazabilidad transparente.** La lectura de entrada asignada es [`ai-architecture-patterns.md`](../../../ai-architecture-topics/ai-architecture-patterns.md), que presenta RAG, agentes, tuberías y orquestación como patrones. Esta unidad añade una explicación inicial separada para no presentar esos patrones como fundamentos ya cubiertos por una fuente original.

## 1. Pregunta introductoria

Un portal ficticio de orientación universitaria debe responder preguntas frecuentes. ¿Qué parte del problema requiere reglas explícitas, qué parte podría usar un modelo y qué afirmación debe quedar respaldada por una fuente?

## 2. Objetivos de aprendizaje

- Distinguir datos, un modelo, una predicción y una decisión operativa.
- Explicar por qué una salida probable no equivale a evidencia ni autorización.
- Elegir una prueba pequeña y una revisión humana para un caso de bajo riesgo.

## 3. Prerrequisitos

Haber completado M00 o distinguir una consulta de una operación que cambia datos. No se requieren cuentas, modelos, datos reales, red ni instalaciones; el laboratorio usa Markdown y Python 3 estándar.

## 4. Explicación sencilla

Un sistema de IA recibe representaciones de información y produce una salida según un procedimiento aprendido o definido. Esa salida puede servir para clasificar, resumir o proponer, pero no convierte una respuesta en verdadera ni le concede permiso para actuar. La arquitectura decide qué entra, cómo se revisa, dónde se conserva evidencia y qué sucede cuando la confianza no basta.

## 5. Analogía

Una persona tutora puede sugerir qué tema estudiar a partir de ejercicios anteriores, pero una sugerencia no reemplaza el reglamento ni aprueba una matrícula. El expediente oficial conserva la decisión; la tutora explica, pide confirmación o deriva cuando no tiene respaldo.

## 6. Fundamentos técnicos

- **Datos:** ejemplos o registros usados como entrada; su origen y vigencia condicionan la salida.
- **Modelo:** mecanismo que transforma una entrada en una salida según parámetros o reglas; no es una fuente oficial.
- **Predicción o generación:** resultado propuesto para una entrada; puede ser incierto, incompleto o incorrecto.
- **Evaluación:** conjunto de casos y criterios definidos antes de confiar en una capacidad.
- **Humano en el circuito:** una persona revisa, confirma o rechaza cuando el impacto lo exige.
- **Límite de acción:** una respuesta puede informar; un cambio de expediente requiere autorización y controles independientes.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    Q[Pregunta] --> I[Entrada y contexto autorizado]
    I --> M[Modelo o regla]
    M --> O[Propuesta de respuesta]
    F[Fuente vigente] --> V[Verificación]
    O --> V
    V -->|respaldo suficiente| R[Respuesta con fuente]
    V -->|sin respaldo o alto impacto| H[Revisión humana]
    H --> A[Acción autorizada, si procede]
```

## 8. Casos de uso

- Una herramienta propone etiquetas para ordenar preguntas frecuentes, que una persona revisa antes de publicarlas.
- Un asistente resume una fuente vigente y muestra el enlace para que el estudiante compruebe el contexto.
- Un formulario convencional, no un modelo, recoge una solicitud que modifica un proceso administrativo.

Los ejemplos son ficticios y no describen políticas universitarias reales.

## 9. Ventajas y desventajas

| Enfoque | Ventaja | Riesgo o costo |
|---|---|---|
| Regla explícita | Predecible y fácil de auditar | Cubre pocos casos cambiantes |
| Modelo | Puede manejar variación en entradas | Requiere evaluación y puede fallar fuera de sus casos |
| Revisión humana | Aporta juicio y rendición de cuentas | Añade tiempo y capacidad operativa |
| Automatizar una acción | Reduce pasos repetitivos | Exige permisos, límites y recuperación ante error |

## 10. Comparación con alternativas

No toda pregunta necesita un modelo. Para una norma fija, una página o regla puede ser más verificable. Para lenguaje variable, un modelo puede proponer una respuesta, pero se compara con búsqueda o derivación usando los mismos casos. Cuando hay efecto sobre un expediente, la alternativa base es una confirmación humana y un servicio con autorización, no una decisión automática.

## 11. Criterios de decisión arquitectónica

1. Define la tarea y el daño si la salida falla.
2. Identifica origen, permiso y vigencia de cada dato de entrada.
3. Define casos de evaluación, medida y umbral antes de afirmar utilidad.
4. Elige si la salida informa, recomienda o inicia una acción; para acciones, separa autorización del modelo.
5. Registra cuándo se deriva a una persona, qué evidencia se conserva y qué cambio obliga a reevaluar.

## 12. Laboratorio práctico

1. Crea `plan-ia.md` para el portal ficticio con `TAREA:`, `ENTRADA:`, `SALIDA:`, `RIESGO:`, `EVALUACION:`, `UMBRAL:`, `DERIVACION:` y `ACCION:`.
2. Escoge una tarea de **clasificar preguntas** o **resumir una fuente ficticia**. Declara que la salida no modifica datos y cuándo debe revisarla una persona.
3. Ejecuta desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('plan-ia.md').read_text(encoding='utf-8')
etiquetas = ('TAREA:', 'ENTRADA:', 'SALIDA:', 'RIESGO:', 'EVALUACION:',
             'UMBRAL:', 'DERIVACION:', 'ACCION:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 8 etiquetas presentes.')
PY
```

**Entrega y criterio:** `plan-ia.md` y la salida exacta. El verificador no evalúa un modelo ni mide sesgo, exactitud o seguridad.

## 13. Errores frecuentes

- Tratar una salida convincente como una fuente o un hecho comprobado.
- Evaluar solo casos fáciles o después de poner una función en uso.
- Automatizar una modificación de datos sin autorización independiente.
- Ocultar que una persona debe decidir ante evidencia insuficiente.

## 14. Evaluación formativa

Resuelve la [evaluación M04](evaluacion.md), de **100 puntos**, al terminar el laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si la herramienta acierta en la mayoría de preguntas simples pero falla en una excepción que afecta un trámite, ¿qué cambio harías primero: ampliar automatización, mejorar evaluación o derivar más casos? Justifica con el riesgo.

## 16. Conclusiones

La IA no sustituye evidencia, autorización ni evaluación. Un diseño inicial responsable delimita tarea, datos, salida, riesgo y revisión humana antes de elegir un patrón más complejo.

## 17. Referencias verificables

- [Lectura de entrada del repositorio: AI Architecture Patterns](../../../ai-architecture-topics/ai-architecture-patterns.md).
- [NIST: AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
- [Google: Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course).
- [OECD: AI principles](https://oecd.ai/en/ai-principles).
