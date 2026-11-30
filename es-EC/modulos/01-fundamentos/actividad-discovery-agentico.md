# Actividad: discovery agéntico con evidencia verificable

> **Material pedagógico propio.** Esta actividad profundiza M01 y corresponde al **Sprint 0: Descubrimiento** del proyecto ABP. Usa preparación invertida: revise M01 antes de la sesión y lleve una hipótesis de problema, no una solución prefabricada.

## Objetivo

Delimitar un problema ficticio para un servicio de seguimiento de solicitudes, convertirlo en requisitos y atributos de calidad verificables, y decidir qué puede apoyar un agente sin delegarle la responsabilidad humana. Al finalizar, podrá producir un brief, criterios de aceptación, ASR y una bitácora de verificación trazables.

## Prerrequisitos

- Haber completado o repasado M01: necesidad, requisito funcional, restricción, escenario de calidad y ASR.
- Editor de texto y Python 3 estándar (`python3 --version`).
- Un directorio local vacío; no se requieren cuentas, red, modelos, APIs ni datos reales.

## Situación y reglas de trabajo

Una cooperativa **ficticia** quiere informar a sus socios el estado de una solicitud. El equipo sólo puede usar estos estados: `recibida`, `en_revision` y `resuelta`. No puede almacenar nombres, números de identificación ni datos financieros.

Trabaje como product owner, arquitecto/a y revisor/a humano/a. Si consulta un agente disponible localmente, úselo sólo para proponer preguntas o detectar ambigüedades: registre la consulta y contraste cada resultado. La actividad también se completa sin agente. No ejecute acciones externas ni use información institucional real.

## Procedimiento

1. Cree un directorio de trabajo local, por ejemplo `discovery-agentico`, y dentro los archivos `brief.md`, `evidencia.md` y `verificar.py`.
2. En `brief.md`, describa el problema y el actor; incluya exactamente estas etiquetas, una por línea: `PROBLEMA:`, `ACTOR:`, `ALCANCE:`, `FUERA_DE_ALCANCE:`, `FUNCION:`, `RESTRICCION:`, `ASR:`, `ESCENARIO:`, `ACEPTACION_1:`, `ACEPTACION_2:` y `RIESGO:`. Reemplace los marcadores por decisiones propias.
3. Escriba dos criterios de aceptación observables. Uno debe comprobar que un socio ficticio consulta sólo un estado permitido; el otro debe impedir que el artefacto use datos personales.
4. Formule un ASR y un escenario de calidad con fuente, estímulo, entorno, artefacto, respuesta y medida. Declare cómo se probaría sin conectar con un sistema externo.
5. En `evidencia.md`, añada `USO_DE_IA:` (`sin_agente` o una descripción transparente), `PROPUESTA:`, `VERIFICACION_HUMANA:`, `DECISION:` y `RIESGO_RESIDUAL:`. Si no usó un agente, explique qué pregunta habría sido apropiada y por qué el equipo mantuvo la decisión.
6. Copie este verificador en `verificar.py` y ejecútelo con `python3 verificar.py`:

```python
from pathlib import Path

brief = Path("brief.md").read_text(encoding="utf-8")
evidencia = Path("evidencia.md").read_text(encoding="utf-8")
requeridas = (
    "PROBLEMA:", "ACTOR:", "ALCANCE:", "FUERA_DE_ALCANCE:", "FUNCION:",
    "RESTRICCION:", "ASR:", "ESCENARIO:", "ACEPTACION_1:",
    "ACEPTACION_2:", "RIESGO:",
)
registro = ("USO_DE_IA:", "PROPUESTA:", "VERIFICACION_HUMANA:",
            "DECISION:", "RIESGO_RESIDUAL:")
faltan = [x for x in requeridas if x not in brief] + [x for x in registro if x not in evidencia]
prohibidos = ("nombre real", "cedula", "cédula", "cuenta bancaria")
if faltan:
    raise SystemExit("Faltan etiquetas: " + ", ".join(faltan))
if "[" in brief or "]" in brief:
    raise SystemExit("Reemplace los marcadores entre corchetes en brief.md.")
if any(x in (brief + evidencia).lower() for x in prohibidos):
    raise SystemExit("Use únicamente datos ficticios; retire datos personales.")
print("Discovery aprobado: estructura, trazabilidad y datos ficticios verificables.")
```

7. Revise manualmente que el verificador no prueba la calidad de la decisión: contraste el ASR, los criterios y el riesgo con el caso. Corrija y vuelva a ejecutar si encuentra una afirmación sin evidencia.

## Evidencia esperada

- `brief.md` con problema, alcance, requisito, restricción, dos criterios de aceptación, ASR, escenario de calidad y riesgo.
- `evidencia.md` con declaración de uso o no uso de IA, verificación humana y decisión final.
- Salida local: `Discovery aprobado: estructura, trazabilidad y datos ficticios verificables.`
- Una explicación oral breve que conecte el ASR con una decisión posterior de arquitectura.

## Criterios de aceptación

- Los tres estados del caso son los únicos estados prometidos; no se inventan integraciones ni datos reales.
- Los criterios de aceptación son observables y uno protege explícitamente la ausencia de datos personales.
- El escenario de calidad contiene una medida y condiciones de prueba locales.
- El registro diferencia una sugerencia de agente de la verificación y decisión humanas.
- El comando de verificación termina correctamente; su salida se conserva junto a los archivos.

## Reflexión

¿Qué daño produciría convertir una respuesta de un agente en requisito sin hablar con el actor del caso? Indique una pregunta que el agente puede ayudar a explorar y una decisión que debe seguir siendo humana, justificándolo con el riesgo residual identificado.

## Rúbrica (100 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Problema, actor, alcance y exclusiones coherentes | 20 | Brief delimitado sin datos reales ni promesas no justificadas. |
| Requisitos y criterios de aceptación verificables | 25 | Dos criterios observables conectados con el caso. |
| ASR y escenario de calidad medible | 25 | Impacto arquitectónico, medida y forma de prueba explícitos. |
| Gobierno responsable del apoyo agéntico | 20 | Bitácora transparente y decisión humana contrastada. |
| Reproducibilidad y reflexión | 10 | Verificador aprobado y reflexión que reconoce un límite. |
