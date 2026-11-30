# Módulo 06 · Agentes y sistemas multiagente

> **Material pedagógico propio.** Primera unidad panorámica e introductoria (Etapas B y C); no es una traducción.
>
> **Cobertura declarada:** introduce ciclos de agente, herramientas, estado, aprobación y orquestación a partir de [`ai-agents.md`](../../../ai-architecture-topics/ai-agents.md) y [`orchestration-frameworks.md`](../../../ai-architecture-topics/orchestration-frameworks.md). No implementa ReAct, frameworks, APIs, automatización de acciones, ni protocolos multiagente; esas áreas requieren unidades posteriores. Un sistema con varios agentes no se declara necesario ni más seguro por defecto.

## 1. Pregunta introductoria

Una mesa de ayuda ficticia de una universidad recibe solicitudes repetitivas y algunas excepcionales. ¿Qué tarea puede proponer un agente, cuál debe aprobar una persona y cuándo basta un flujo determinista?

## 2. Objetivos de aprendizaje

- Distinguir una respuesta única, un flujo determinista y un agente con herramientas.
- Definir límites de objetivo, herramientas, estado, presupuesto y aprobaciones.
- Decidir si un segundo agente aporta una responsabilidad verificablemente distinta.

## 3. Prerrequisitos

Completar M04 y M07, o poder explicar que una salida de modelo no es autorización y que una herramienta tiene contrato. Se usa Markdown y Python 3 estándar; no hay cuentas, red ni operaciones externas.

## 4. Explicación sencilla

Un agente combina un objetivo, contexto, estado y herramientas para decidir el siguiente paso. Esa capacidad crea incertidumbre: una herramienta puede fallar, una salida puede ser errónea y una acción puede tener efecto durable. La arquitectura limita qué puede hacer, durante cuánto tiempo y cuándo debe detenerse para pedir confirmación.

## 5. Analogía

Un asistente de ventanilla puede ordenar solicitudes y preparar un borrador, pero no concede una beca. La persona responsable conoce las reglas, revisa el expediente y confirma la decisión. Añadir otra ventanilla solo sirve si su tarea es diferente y la coordinación mejora el servicio.

## 6. Fundamentos técnicos

- **Objetivo y estado:** el objetivo delimita el resultado; el estado durable registra progreso, evidencia y aprobación.
- **Plan y paso:** el agente propone un siguiente paso dentro de límites, no una secuencia ilimitada.
- **Herramienta:** contrato tipado con alcance, entradas, salida, errores y si tiene efectos.
- **Aprobación humana:** puerta explícita antes de un impacto relevante; no es un texto opcional en un prompt.
- **Orquestación:** coordina pasos, plazos y recuperación; puede ser un flujo sencillo, no necesariamente un framework.
- **Multiagente:** separa responsabilidades cuando sus contextos, políticas o criterios son distintos y el costo de coordinación se justifica.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    U[Solicitud] --> A[Agente: propone paso]
    A --> S[(Estado y evidencia)]
    A --> T[Herramienta de solo lectura]
    T --> A
    A --> G{¿Acción con impacto?}
    G -->|No| R[Respuesta o borrador]
    G -->|Sí| H[Aprobación humana]
    H -->|Aprobada| D[Servicio de dominio autorizado]
    H -->|Rechazada| R
```

## 8. Casos de uso

- Un agente clasifica solicitudes ficticias y prepara un borrador para que la mesa de ayuda lo revise.
- Un flujo determinista consulta horarios aprobados sin necesitar planificación ni herramienta de escritura.
- Dos roles separados analizan documentación y verifican que un borrador cite una fuente; se detienen si no hay evidencia.

## 9. Ventajas y desventajas

| Enfoque | Ventaja | Costo o riesgo |
|---|---|---|
| Respuesta única | Menos estado y operación | No resuelve tareas de varios pasos |
| Flujo determinista | Predecible y fácil de probar | Maneja menos variación |
| Agente acotado | Puede elegir pasos y usar contexto | Requiere límites, evaluación y observación |
| Multiagente | Separa especialidades | Coordinación, fallos y trazabilidad adicionales |

## 10. Comparación con alternativas

Si la secuencia es conocida, un flujo convencional ofrece mejor previsibilidad. Un agente es razonable cuando la tarea requiere escoger entre pasos permitidos y hay evidencia para evaluarlo. Varios agentes se comparan contra un único flujo: solo se justifican si la separación de rol reduce un riesgo o mejora una verificación medible.

## 11. Criterios de decisión arquitectónica

1. Declara objetivo, dato permitido, tiempo, costo y máximo de pasos.
2. Clasifica cada herramienta como lectura o efecto; para efectos, exige contrato, autorización y aprobación.
3. Persiste estado, evidencia, resultado y motivo de detención fuera del prompt.
4. Define salida segura ante error: borrador, derivación o cancelación; no inventes una finalización.
5. Añade un agente solo con responsabilidad, artefacto y criterio de aceptación propios.

## 12. Laboratorio práctico

1. Crea `diseno-agente.md` con `OBJETIVO:`, `ESTADO:`, `HERRAMIENTA:`, `LECTURA_O_EFECTO:`, `LIMITE:`, `APROBACION:`, `FALLO:`, `EVIDENCIA:` y `SEGUNDO_ROL:` para la mesa de ayuda ficticia.
2. Diseña una herramienta de **solo lectura** y declara que el agente produce un borrador sin cambiar registros. Indica si necesitas segundo rol y por qué.
3. Ejecuta desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('diseno-agente.md').read_text(encoding='utf-8')
etiquetas = ('OBJETIVO:', 'ESTADO:', 'HERRAMIENTA:', 'LECTURA_O_EFECTO:',
             'LIMITE:', 'APROBACION:', 'FALLO:', 'EVIDENCIA:', 'SEGUNDO_ROL:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 9 etiquetas presentes.')
PY
```

**Entrega:** `diseno-agente.md` y la salida indicada. El script no prueba que el agente planifique bien, sea seguro ni cumpla políticas.

## 13. Errores frecuentes

- Confundir una herramienta disponible con permiso para usarla.
- Guardar aprobaciones o progreso solo dentro del prompt.
- Añadir agentes sin un límite de pasos, un rol exclusivo o evidencia de valor.
- Reintentar una acción con efecto sin idempotencia ni revisión.
- Llamar “humano en el circuito” a una revisión que se puede omitir.

## 14. Evaluación formativa

Resuelve la [evaluación M06](evaluacion.md), de **100 puntos**. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si un agente resuelve más solicitudes al quitar la aprobación, pero aumenta los casos corregidos por el personal, ¿qué medición y límite usarías antes de ampliar autonomía?

## 16. Conclusiones

Un agente es un sistema con autoridad limitada, no solo un modelo con un nombre. Objetivo, estado durable, contratos de herramientas, límites y aprobación hacen revisable su comportamiento. Esta introducción no valida autonomía ni despliegues reales.

## 17. Referencias verificables

- [Fuente de alcance: AI Agents](../../../ai-architecture-topics/ai-agents.md).
- [Fuente de alcance: Orchestration Frameworks](../../../ai-architecture-topics/orchestration-frameworks.md).
- [NIST AI RMF Playbook](https://airc.nist.gov/AI_RMF_Knowledge_Base/Playbook) — controles y gestión operativa de riesgos.
- [OWASP Agentic Security Initiative](https://genai.owasp.org/initiatives/agentic-security-initiative/) — riesgos y mitigaciones para sistemas agénticos.
