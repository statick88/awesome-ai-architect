# Módulo 10 · Seguridad, evaluación y observabilidad

> **Material pedagógico propio (es-EC).** Unidad panorámica introductoria de las etapas A/C; no es traducción de los seis documentos asignados. La cobertura es deliberadamente inicial: presenta controles defensivos, evaluación y observabilidad, y no enseña explotación, evasión ni flujos ofensivos.

## 1. Pregunta introductoria

Un asistente ficticio responde sobre trámites universitarios. ¿Cómo decidirías que una respuesta es suficientemente respaldada, qué eventos mínimos registrarías y cuándo la derivarías a una persona?

## 2. Objetivos de aprendizaje

- Decidir controles defensivos proporcionales al riesgo de una entrada, salida o acción de un sistema de IA.
- Diseñar una evaluación reproducible con casos, criterio, umbral y tratamiento de fallos antes de cambiar un sistema.
- Justificar un conjunto mínimo de telemetría que permita investigar calidad, costo y seguridad sin registrar contenido personal innecesario.

## 3. Prerrequisitos

Haber completado M03 y M04, o distinguir una respuesta informativa de una acción que modifica datos. No se requieren credenciales, cuentas externas, datos personales ni herramientas de ataque; el laboratorio usa Markdown y Python 3 estándar.

## 4. Explicación sencilla

Seguridad reduce riesgos mediante límites, permisos y revisión. Evaluación comprueba una afirmación de calidad con casos definidos. Observabilidad permite entender el comportamiento real mediante señales técnicas. Ninguna reemplaza a las otras: un filtro sin medición no demuestra eficacia; una métrica sin límites no impide una acción indebida; y un registro excesivo crea un riesgo de privacidad.

## 5. Analogía

Una biblioteca no deja que cualquier persona cambie su catálogo: verifica el rol, registra el cambio necesario y permite revisar qué ocurrió. También revisa si el catálogo devuelve el libro correcto. Guardar cada conversación privada de las personas no es necesario para saber que el sistema está lento o falla.

## 6. Fundamentos técnicos

- **Defensa en profundidad:** controles complementarios en entrada, contexto, herramientas, salida y operación; ningún control único es suficiente.
- **Mínimo privilegio:** una identidad o servicio recibe solo los permisos indispensables y por el tiempo necesario.
- **Evaluación:** conjunto versionado de casos con resultado esperado, criterio y umbral; separa medición de anécdotas.
- **Trazabilidad (trace):** correlación de componentes de una solicitud con un identificador técnico que no sea un dato personal.
- **Señales:** métricas agregadas, logs con retención limitada y trazas; cada una responde preguntas distintas.
- **Derivación segura:** ante política, evidencia o confianza insuficientes, no inventar ni ejecutar; explicar el límite y remitir al canal autorizado.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    Q[Solicitud] --> I[Validación de entrada]
    I --> P[Política y permisos]
    P -->|permitida| S[Servicio de respuesta]
    P -->|riesgo o duda| H[Derivación humana]
    S --> V[Validación de salida]
    V --> R[Respuesta o rechazo seguro]
    I --> T[Telemetría minimizada]
    P --> T
    V --> T
    T --> E[Evaluación y revisión]
```

## 8. Casos de uso

- Un portal ficticio responde solo con fuentes aprobadas y deriva solicitudes que pretenden cambiar una matrícula.
- Un equipo compara dos versiones de un flujo con el mismo conjunto de preguntas ficticias, sin exponer información institucional.
- Operación recibe una alerta por aumento de derivaciones o latencia y revisa una muestra autorizada según una política de retención.

## 9. Ventajas y desventajas

| Práctica | Ventaja | Límite o costo |
|---|---|---|
| Reglas y permisos explícitos | Auditables y rápidos para límites conocidos | No cubren toda ambigüedad |
| Revisión humana | Maneja excepciones y alto impacto | Requiere capacidad y criterios consistentes |
| Evaluación con casos fijos | Permite comparar cambios | Puede no representar casos futuros |
| Telemetría minimizada | Reduce exposición y facilita diagnóstico | Requiere diseño para no perder la señal necesaria |

## 10. Comparación con alternativas

Un bloqueo general puede reducir exposición pero también impedir consultas legítimas; compáralo con límites específicos y derivación. Los logs de texto completo parecen cómodos, pero se comparan con identificadores técnicos, conteos y muestreo autorizado. Para una acción sensible, un formulario con autorización independiente suele ser preferible a intentar que un modelo decida si procede.

## 11. Criterios de decisión arquitectónica

1. Clasifica la acción por impacto y define qué no puede hacer el sistema.
2. Determina política, identidad, permiso y fuente autorizada antes de procesar.
3. Crea casos de evaluación que incluyan éxito, ausencia de evidencia y derivación, sin datos reales.
4. Define métrica, umbral, propietario, retención y acceso de cada señal observada.
5. Registra cómo se revierte un cambio, quién revisa excepciones y qué resultado activa una reevaluación.

## 12. Laboratorio práctico

Crea `plan-control.md` para el asistente ficticio con ocho etiquetas: `ACTIVO:`, `RIESGO:`, `LIMITE:`, `PERMISO:`, `CASOS:`, `UMBRAL:`, `SENAL:` y `RETENCION:`. Incluye un caso de derivación por evidencia insuficiente y declara que no se conservan nombres, documentos ni texto completo de solicitudes. No pruebes defensas contra sistemas reales ni envíes información a servicios externos.

Ejecuta en el mismo directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('plan-control.md').read_text(encoding='utf-8')
etiquetas = ('ACTIVO:', 'RIESGO:', 'LIMITE:', 'PERMISO:', 'CASOS:',
             'UMBRAL:', 'SENAL:', 'RETENCION:')
faltan = [e for e in etiquetas if e not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 8 etiquetas presentes.')
PY
```

**Entrega y verificación:** `plan-control.md` y la salida exacta. El verificador no demuestra que un control sea seguro, completo, legalmente suficiente o eficaz.

## 13. Errores frecuentes

- Tratar una regla de contenido como sustituto de permisos y confirmación.
- Medir solo respuestas correctas e ignorar derivaciones, falsos bloqueos, latencia y costo.
- Registrar contenido sensible por defecto o conservarlo sin plazo definido.
- Cambiar modelo, política y conjunto de casos al mismo tiempo sin línea base.
- Interpretar una evaluación pequeña como garantía de seguridad.

## 14. Evaluación formativa

Resuelve la [evaluación M10](evaluacion.md), de **100 puntos**, después del laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si los controles bloquean una consulta legítima sobre un trámite, ¿qué evidencia necesitas antes de relajarlos? Explica cómo evitarías reducir seguridad o privacidad para mejorar una sola métrica.

## 16. Conclusiones

Un sistema confiable limita lo que puede hacer, mide lo que afirma y conserva solo la evidencia operativa necesaria. Seguridad, evaluación y observabilidad se diseñan antes del despliegue y se revisan cuando cambian el riesgo o la evidencia.

## 17. Referencias verificables

- [Lectura fuente: Guardrails](../../../ai-architecture-topics/guardrails.md).
- [Lectura fuente: Evaluation & Observability](../../../ai-architecture-topics/evaluation-and-observability.md).
- [Lectura fuente: Observability](../../../ai-architecture-topics/observability.md).
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
- [OWASP Top 10 for Large Language Model Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/).
- [OpenTelemetry: documentation](https://opentelemetry.io/docs/).
