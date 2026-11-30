# Módulo 08 · SDD y desarrollo asistido por IA

> **Material pedagógico propio.** Primera unidad panorámica e introductoria (Etapas B y C); no es una traducción.
>
> **Cobertura declarada:** introduce una cadena especificación → plan → cambio → prueba → revisión, basada en [`specification-driven-development.md`](../../../ai-for-software-engineering-skills/specification-driven-development.md), [`ai-coding-foundations.md`](../../../ai-for-software-engineering-skills/ai-coding-foundations.md), [`context-model-prompt.md`](../../../ai-for-software-engineering-skills/context-model-prompt.md), [`ai-pr-review-automation.md`](../../../ai-for-software-engineering-skills/ai-pr-review-automation.md), [`legacy-codebase.md`](../../../ai-for-software-engineering-skills/legacy-codebase.md), [`secure-model-selection-and-skills.md`](../../../ai-for-software-engineering-skills/secure-model-selection-and-skills.md) y [`multi-agent-coding-workflows.md`](../../../ai-for-software-engineering-skills/multi-agent-coding-workflows.md). No configura agentes, CI, hooks, revisiones remotas ni selección de proveedores; esos temas quedan para unidades específicas.

## 1. Pregunta introductoria

Un sistema ficticio de biblioteca debe impedir reservas duplicadas. ¿Cómo escribirías una especificación que permita a una persona o IA cambiar una regla sin adivinar qué más puede modificar?

## 2. Objetivos de aprendizaje

- Convertir una petición ambigua en objetivo, criterios de aceptación, no objetivos y prueba.
- Decidir el radio mínimo de cambio y la evidencia necesaria antes de editar.
- Separar propuesta de IA, controles deterministas y aprobación humana.

## 3. Prerrequisitos

Completar M07 o poder definir contexto mínimo, frontera y contrato de herramienta. Se usan Markdown y Python 3 estándar, sin repositorios remotos, dependencias ni acceso a producción.

## 4. Explicación sencilla

El desarrollo guiado por especificación (SDD) fija qué debe ser cierto antes de elegir cómo programarlo. Una IA puede ayudar a investigar, planificar o escribir, pero la especificación, las pruebas y la revisión determinan si el cambio es aceptable. Así se evita que una solicitud como «mejora reservas» termine en una modificación extensa e imposible de verificar.

## 5. Analogía

Una receta para preparar pan indica resultado, ingredientes, restricciones y cómo comprobar cocción. Pedir «haz algo rico» deja demasiadas decisiones ocultas. La IA puede sugerir pasos, pero no puede reemplazar la lista de alergias ni la revisión de quien sirve el alimento.

## 6. Fundamentos técnicos

- **Objetivo:** comportamiento observable que se busca lograr.
- **Criterio de aceptación:** condición comprobable que separa éxito de fracaso.
- **No objetivo:** comportamiento o área que explícitamente no cambia.
- **Contrato:** interfaz, esquema o regla que clientes y pruebas pueden verificar.
- **Radio de cambio:** archivos, rutas y comportamiento autorizados; limita expansión accidental.
- **Prueba y revisión:** evidencia reproducible y revisión humana del diff, riesgos y efectos.
- **Asistencia de IA:** propuesta o ejecución permitida, siempre sujeta a contexto, controles y rendición de cuentas humana.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    S[Especificación: objetivo, límites y prueba] --> P[Plan y supuestos]
    P --> C[Cambio dentro del radio]
    C --> V[Prueba y controles deterministas]
    V --> R[Revisión humana de diff y riesgo]
    R -->|aceptar| M[Integrar]
    R -->|corregir| P
```

## 8. Casos de uso

- Corregir una regla ficticia para que una persona no reserve dos veces el mismo libro en la misma franja.
- Pedir a una IA un plan y casos de borde antes de modificar un módulo desconocido.
- Usar revisión automatizada como primera señal, manteniendo a una persona como responsable de aceptar o rechazar el cambio.

## 9. Ventajas y desventajas

| Práctica | Ventaja | Costo o límite |
|---|---|---|
| Especificación breve | Hace revisable el resultado | Requiere aclarar decisiones temprano |
| Cambio acotado | Reduce regresiones y revisión | Puede requerir otra tarea para alcance adicional |
| IA con pruebas y revisión | Acelera tareas repetibles | No elimina responsabilidad humana |
| Automatización de revisión | Encuentra señales tempranas | Tiene falsos positivos y no autoriza integrar |

## 10. Comparación con alternativas

Para un cambio aislado con fallo conocido, una especificación liviana y una prueba focalizada pueden bastar. Para comportamiento que cruza componentes o afecta datos, se necesita contrato y criterios más explícitos. Codificar desde una conversación sin aceptación verificable es más rápido al inicio, pero deja ambigüedad y dificulta revisión.

## 11. Criterios de decisión arquitectónica

1. Escribe un objetivo observable y un no objetivo antes de pedir edición.
2. Declara entradas, errores y casos límite como criterios de aceptación.
3. Mapea el cambio al área mínima y detente si aparece una dependencia fuera del radio.
4. Exige evidencia reproducible: prueba, validación de contrato o revisión manual claramente descrita.
5. Trata sugerencias y revisiones de IA como evidencia a investigar; las decisiones de integración permanecen bajo responsabilidad humana.

## 12. Laboratorio práctico

1. Crea `spec-reserva.md` con `OBJETIVO:`, `NO_OBJETIVO:`, `REGLA:`, `ACEPTACION:`, `CASO_BORDE:`, `RADIO:`, `PRUEBA:`, `RIESGO:`, `REVISION:` y `RESULTADO:`.
2. Especifica que una reserva ficticia duplicada para la misma persona, libro y franja se rechaza sin alterar reservas de otras personas. Incluye una prueba que indique entrada y resultado esperado; no escribas ni ejecutes código de producción.
3. Ejecuta desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('spec-reserva.md').read_text(encoding='utf-8')
etiquetas = ('OBJETIVO:', 'NO_OBJETIVO:', 'REGLA:', 'ACEPTACION:', 'CASO_BORDE:',
             'RADIO:', 'PRUEBA:', 'RIESGO:', 'REVISION:', 'RESULTADO:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 10 etiquetas presentes.')
PY
```

**Entrega:** `spec-reserva.md` y la salida indicada. El script no valida la regla, no ejecuta software ni demuestra que un sistema real cumpla el contrato.

## 13. Errores frecuentes

- Usar «mejorar» o «moderno» como criterio sin una condición observable.
- Omitir no objetivos y permitir que el cambio invada componentes no revisados.
- Aceptar que una IA «pasó pruebas» sin comando, resultado ni revisión de diff.
- Confundir una aprobación automática con una frontera de seguridad.
- Seleccionar modelo o dar contexto sensible sin clasificación, política ni necesidad.

## 14. Evaluación formativa

Resuelve la [evaluación M08](evaluacion.md), de **100 puntos**, tras el laboratorio. Usa los criterios visibles en la evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si una IA propone cambiar tres módulos para resolver una reserva duplicada, pero la especificación solo autoriza una regla y su prueba, ¿qué evidencia pedirías antes de ampliar el radio?

## 16. Conclusiones

SDD convierte intención en un contrato que se puede discutir, probar y revisar. La IA puede acelerar pasos dentro de una frontera explícita, pero no decide el alcance ni sustituye controles y responsabilidad humana. Esta unidad no certifica procesos de entrega reales.

## 17. Referencias verificables

- [Fuentes de alcance M08: Specification-Driven Development](../../../ai-for-software-engineering-skills/specification-driven-development.md), [AI Coding Foundations](../../../ai-for-software-engineering-skills/ai-coding-foundations.md), [Context, Model & Prompt](../../../ai-for-software-engineering-skills/context-model-prompt.md), [AI PR Review Automation](../../../ai-for-software-engineering-skills/ai-pr-review-automation.md), [Working with Legacy Codebases](../../../ai-for-software-engineering-skills/legacy-codebase.md), [Secure Model Selection](../../../ai-for-software-engineering-skills/secure-model-selection-and-skills.md) y [Multi-Agent Coding Workflows](../../../ai-for-software-engineering-skills/multi-agent-coding-workflows.md).
- [NIST Secure Software Development Framework](https://csrc.nist.gov/Projects/ssdf).
- [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/).
- [GitHub Copilot best practices](https://docs.github.com/en/copilot/using-github-copilot/using-copilot-coding-agent-to-work-on-tasks/best-practices-for-using-copilot-to-work-on-tasks).
