# Plantilla pública · Capstone de SDLC agéntico

> **Objetivo:** integrar los artefactos del curso en un producto agéntico pequeño, verificable y operable en un entorno controlado.  
> **Método:** Aprendizaje Basado en Proyectos; preparación invertida, talleres, evidencias y defensa individual.  
> **Límite:** una demostración local no autoriza producción, acceso a datos reales, credenciales ni acciones externas.

## Resultado esperado

El equipo entrega un asistente ficticio de conocimiento con recuperación trazable y herramientas controladas. Debe responder sólo cuando exista evidencia autorizada, abstenerse cuando no la haya y exigir aprobación humana para cualquier propuesta con efecto.

## Portafolio por sprints

Complete cada tabla con enlaces a archivos, comandos ejecutados y evidencias. Un enlace ausente equivale a evidencia ausente.

### Sprint 0 — Descubrimiento

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Brief y stakeholders | | Problema, usuario, alcance y exclusiones concretos. |
| Historias y criterios | | Cada historia tiene criterios observables. |
| ASR y riesgos | | Riesgos priorizados con mitigación y evidencia. |

**Gate:** no avance si el equipo no puede explicar qué no resolverá el sistema.

### Sprint 1 — Arquitectura

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Diagrama de contexto/contenedores | | Límites de confianza y aprobaciones humanas visibles. |
| ADR-001: procedencia y abstención | | Incluye alternativa descartada y consecuencia. |
| ADR-002: herramientas y privilegios | | Limita acciones y define aprobación. |

**Gate:** las decisiones deben poder revisarse sin conocer al autor ni usar una IA.

### Sprint 2 — Conocimiento y evaluación

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Corpus autorizado y versión | | Sólo datos ficticios o autorizados; sin datos personales. |
| Conjunto de evaluación | | Casos con respuesta/fuente esperada y casos de abstención. |
| Línea base de recuperación | | Devuelve fuente o declara ausencia de evidencia. |

**Gate:** un resultado sin fuente debe abstenerse; una métrica agregada no compensa un fallo peligroso.

### Sprint 3 — Agente y herramientas

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Máquina de estados | | Estados, transiciones, presupuesto y condición de parada. |
| Contrato de herramienta | | Lista permitida, argumentos válidos y mínimo privilegio. |
| Evidencia de aprobación | | La acción simulada queda pendiente hasta decisión humana registrada. |

**Gate:** demuestre una prueba negativa: el sistema rechaza una instrucción fuera de contrato.

### Sprint 4 — Calidad y cambio

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Especificación de cambio | | Intención, no objetivos y criterios de aceptación. |
| Plan y diff acotado | | Cada cambio responde a una especificación. |
| Pruebas y revisión | | Prueba relevante, resultado y decisión humana sobre la crítica asistida. |

**Gate:** no acepte cambios que sólo tengan una explicación generada; exija ejecución o evidencia reproducible.

### Sprint 5 — Operación y aseguramiento

| Entregable | Enlace | Criterio de aceptación |
|---|---|---|
| Artefacto reproducible y configuración separada | | Se puede generar localmente sin secretos ni nube. |
| Telemetría y SLO | | Mide una señal útil, un umbral y una respuesta ante incumplimiento. |
| Runbook y reversión | | Incluye diagnóstico, decisión humana de reversión y preservación de evidencia. |
| Paquete de aseguramiento | | Suite versionada, trazas minimizadas y gate de liberación. |

**Gate:** simule un fallo, demuestre su diagnóstico y bloquee la liberación cuando el umbral falle.

## Bitácora de uso de IA

| Fecha | Herramienta/modelo | Tarea | Entrada compartida | Salida usada | Verificación humana | Decisión final |
|---|---|---|---|---|---|---|
| | | | | | | |

No incluya secretos, información personal ni contenido privado en esta bitácora. Si no se usó IA, regístrelo explícitamente.

## Checklist de defensa individual

Cada integrante debe demostrar que puede:

- Explicar un requisito, ASR y riesgo que influyeron en una decisión.
- Defender un ADR y una alternativa descartada.
- Ejecutar o interpretar una prueba de abstención, autorización o fallo parcial.
- Identificar qué evidencia no permite concluir seguridad o preparación productiva.
- Describir su contribución y el uso verificado —o no uso— de IA.

## Rúbrica final (100 puntos)

| Criterio | Puntos | Insuficiente | Logrado |
|---|---:|---|---|
| Problema, requisitos y arquitectura | 25 | Artefactos desconectados o decisiones sin justificación | Trazabilidad desde problema a ADR y trade-off defendible |
| RAG, agentes y controles | 25 | Respuestas/acciones sin fuente, límites o aprobación | Procedencia, abstención, contrato y prueba negativa demostrables |
| Calidad y entrega | 20 | No hay prueba o no se puede reproducir el cambio | Especificación, pruebas, revisión y artefacto verificables |
| Operación y aseguramiento | 15 | No hay señal, umbral ni manejo de fallo | SLO, trazas, runbook y bloqueo ante gate fallido |
| Defensa y reflexión profesional | 15 | No distingue su aporte de una salida de IA | Justifica decisiones, límites y aprendizaje individual |

Aprobación: **70/100**, sin fallos críticos de seguridad, procedencia o autorización. Un fallo crítico bloquea la demostración aunque el puntaje acumulado sea suficiente.

## Retroalimentación y mejora

Después de la defensa, complete:

1. **Evidencia más sólida:** ¿qué artefacto permitiría a otra persona revisar la solución?
2. **Riesgo residual:** ¿qué no se validó y por qué?
3. **Mejora prioritaria:** ¿qué cambio pequeño reduciría más riesgo o incertidumbre?
4. **Lección sobre IA:** ¿dónde ayudó y dónde no podía sustituir el juicio profesional?
