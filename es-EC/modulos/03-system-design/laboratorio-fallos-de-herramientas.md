# Laboratorio: fallos parciales de herramientas agénticas

> **Material pedagógico propio.** Este laboratorio profundiza M03 y prepara el gate de operación del proyecto ABP. Simula localmente una herramienta de consulta; no llama APIs, no requiere credenciales y no ejecuta efectos externos.

## Objetivo

Diseñar una respuesta segura ante timeout, error transitorio y resultado tardío de una herramienta usada por un agente. El estudiante modelará estado durable, clave idempotente, límite de tiempo, degradación y aprobación humana, y demostrará el manejo con una simulación determinista.

## Prerrequisitos

- M01 y M02: ASR, ADR, límites y contratos de herramientas.
- M03: fallo parcial, timeout, idempotencia, estado durable, consistencia y degradación.
- Python 3 estándar y editor de texto. La actividad se ejecuta sólo en un directorio local vacío.

## Caso de trabajo

El agente ficticio `ConsultaEstado` usa una herramienta de sólo lectura para consultar una solicitud. La interfaz tiene un plazo de 2 segundos. La herramienta puede responder `ok`, tardar demasiado o devolver `error_transitorio`. Cuando no hay respuesta confirmada, el agente debe informar `pendiente`; nunca debe afirmar `resuelta` ni enviar una notificación. Toda notificación queda como solicitud para aprobación humana.

## Procedimiento

1. Cree un directorio vacío y los archivos `plan-fallos.md`, `simular.py` y `verificar.py`.
2. En `plan-fallos.md`, escriba una línea para cada etiqueta: `ESTADO_DURABLE:`, `CLAVE_IDEMPOTENTE:`, `DEADLINE:`, `TIMEOUT:`, `TIMEOUT_RESPUESTA:`, `ERROR_RESPUESTA:`, `TARDIA_RESPUESTA:`, `REINTENTO:`, `APROBACION_HUMANA:`, `METRICA:` y `REVISION:`. Explique qué respuesta recibe la persona en cada fallo y cómo se evita duplicar una solicitud.
3. Copie en `simular.py` el siguiente programa. Ejecútelo con `python3 simular.py` y conserve su salida en `traza.txt` mediante `python3 simular.py | tee traza.txt`.

```python
CASOS = (
    ("ok", "resuelta"),
    ("timeout", "pendiente"),
    ("error_transitorio", "pendiente"),
    ("respuesta_tardia", "pendiente"),
)

vistas = {}
for clave, respuesta_esperada in CASOS:
    estado_durable = "recibida"
    if clave == "ok":
        estado_durable = "resuelta"
    # Un timeout o una respuesta tardía no confirma que la herramienta no actuó.
    vista = estado_durable if clave == "ok" else "pendiente"
    vistas[clave] = vista
    print(f"caso={clave} durable={estado_durable} vista={vista} aprobacion=pendiente")
    assert vista == respuesta_esperada

assert len(vistas) == 4
print("Simulación aprobada: los fallos degradan sin afirmar resultados no confirmados.")
```

4. Explique en `plan-fallos.md` por qué `respuesta_tardia` conserva una vista `pendiente` aunque el estado durable pudiera cambiar después. Indique qué proceso local de reconciliación revisaría la clave idempotente antes de actualizar la vista.
5. Copie el siguiente verificador en `verificar.py` y ejecútelo con `python3 verificar.py`:

```python
from pathlib import Path

plan = Path("plan-fallos.md").read_text(encoding="utf-8")
traza = Path("traza.txt").read_text(encoding="utf-8")
etiquetas = (
    "ESTADO_DURABLE:", "CLAVE_IDEMPOTENTE:", "DEADLINE:", "TIMEOUT:",
    "TIMEOUT_RESPUESTA:", "ERROR_RESPUESTA:", "TARDIA_RESPUESTA:",
    "REINTENTO:", "APROBACION_HUMANA:", "METRICA:", "REVISION:",
)
faltan = [x for x in etiquetas if x not in plan]
if faltan:
    raise SystemExit("Faltan etiquetas: " + ", ".join(faltan))
requeridas = ("caso=timeout", "caso=error_transitorio", "caso=respuesta_tardia",
              "vista=pendiente", "Simulación aprobada")
if any(x not in traza for x in requeridas):
    raise SystemExit("La traza no demuestra todos los fallos esperados.")
if "[" in plan or "]" in plan:
    raise SystemExit("Reemplace los marcadores entre corchetes.")
print("Laboratorio aprobado: plan y traza de fallos parciales completos.")
```

6. Revise con una pareja: una persona intenta interpretar el timeout como ausencia de efecto; la otra debe refutarlo con el estado durable, la clave y la respuesta degradada. Registre una mejora en `REVISION:`.

## Evidencia esperada

- `plan-fallos.md` con política de timeout, reintento, idempotencia, estado durable, aprobación y métrica.
- `traza.txt` con cuatro casos y el mensaje `Simulación aprobada: los fallos degradan sin afirmar resultados no confirmados.`
- Salida local: `Laboratorio aprobado: plan y traza de fallos parciales completos.`
- Una explicación de la reconciliación que no confunda timeout con ausencia de efecto.

## Criterios de aceptación

- Los casos timeout, error transitorio y respuesta tardía presentan `pendiente`, no una confirmación inventada.
- El plan asocia una clave idempotente con estado durable y define una revisión o reconciliación.
- La aprobación humana se conserva para cualquier notificación o efecto externo.
- Existe una métrica para detectar pendientes que no se reconcilian o reintentos excesivos.
- Ambos scripts pasan localmente con Python estándar y sin conexión de red.

## Reflexión

¿En qué tipo de dato no sería aceptable mostrar `pendiente` durante mucho tiempo? Proponga una métrica y un límite que obliguen a cambiar el diseño, explicando el intercambio entre disponibilidad, certeza y experiencia de la persona.

## Rúbrica (100 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Modelo de fallo parcial y respuesta degradada | 25 | Distingue timeout, error y respuesta tardía sin inventar certeza. |
| Estado, idempotencia y reconciliación | 25 | Clave, estado durable y proceso de revisión evitan duplicación. |
| Seguridad de la herramienta | 20 | Conserva sólo lectura y aprobación humana para efectos externos. |
| Evidencia reproducible de la simulación | 20 | Traza completa y verificador aprobado en entorno local. |
| Reflexión y mejora por pares | 10 | Explicita un límite y una condición que exigiría rediseño. |
