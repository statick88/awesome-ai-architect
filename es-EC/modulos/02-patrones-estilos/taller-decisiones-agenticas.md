# Taller: decisiones arquitectónicas para un agente con herramientas

> **Material pedagógico propio.** Este taller profundiza M02 y enlaza el **Sprint 1: Arquitectura** con el Sprint 3 del ABP. Se realiza después de la preparación invertida de M02 y convierte una comparación de estilos en un ADR revisable.

## Objetivo

Comparar dos diseños para un agente ficticio que consulta el estado de solicitudes, delimitar sus herramientas y registrar una decisión arquitectónica que mantenga autorización humana para todo efecto externo.

## Prerrequisitos

- M01: requisitos, ASR y escenarios de calidad.
- M02: estilos, eventos, límites, ADR y consecuencias.
- Editor de texto y Python 3 estándar. No requiere cuentas, red, paquetes, modelos ni servicios externos.

## Caso de trabajo

El agente ficticio `ConsultaEstado` recibe una clave de solicitud y puede leer un estado simulado. Si una persona pide una notificación, el agente **no** la envía: crea una solicitud pendiente de aprobación humana. Compare estas opciones:

- **Opción A:** monolito modular con los módulos `consulta`, `politica` y `aprobacion`.
- **Opción B:** servicio de consulta y consumidor de evento `NotificacionSolicitada`.

No hay una opción universalmente correcta. La decisión debe responder al atributo prioritario, a los riesgos de duplicación y al costo operativo del caso.

## Procedimiento

1. En un directorio local vacío, cree `adr-001.md`, `contrato-herramienta.md` y `verificar.py`.
2. En `adr-001.md`, documente las etiquetas `CONTEXTO:`, `ASR:`, `OPCION_A:`, `OPCION_B:`, `DECISION:`, `ALTERNATIVA_DESCARTADA:`, `CONSECUENCIA:`, `METRICA:` y `REVISION:`. La métrica debe indicar qué observaría el equipo para revisar la decisión.
3. En `contrato-herramienta.md`, documente `HERRAMIENTA:`, `ENTRADA:`, `SALIDA:`, `PERMISO:`, `EFECTO_EXTERNO:`, `APROBACION_HUMANA:`, `DUPLICADO:` y `FALLO:`. Declare `PERMISO: solo_lectura` para la consulta y deje claro que una notificación sólo queda pendiente.
4. Imagine que un agente recomendó una de las opciones. Añada al ADR una nota bajo `DECISION:` que separe la recomendación hipotética de la razón humana que la acepta, cambia o rechaza. No necesita usar un agente real.
5. Copie este verificador en `verificar.py` y ejecútelo con `python3 verificar.py`:

```python
from pathlib import Path

adr = Path("adr-001.md").read_text(encoding="utf-8")
contrato = Path("contrato-herramienta.md").read_text(encoding="utf-8")
adr_tags = ("CONTEXTO:", "ASR:", "OPCION_A:", "OPCION_B:", "DECISION:",
            "ALTERNATIVA_DESCARTADA:", "CONSECUENCIA:", "METRICA:", "REVISION:")
contrato_tags = ("HERRAMIENTA:", "ENTRADA:", "SALIDA:", "PERMISO:",
                 "EFECTO_EXTERNO:", "APROBACION_HUMANA:", "DUPLICADO:", "FALLO:")
faltan = [x for x in adr_tags if x not in adr] + [x for x in contrato_tags if x not in contrato]
if faltan:
    raise SystemExit("Faltan etiquetas: " + ", ".join(faltan))
texto = contrato.lower()
if "solo_lectura" not in texto or "pendiente" not in texto or "aprob" not in texto:
    raise SystemExit("El contrato debe limitar la consulta y requerir aprobación humana.")
if "[" in adr + contrato or "]" in adr + contrato:
    raise SystemExit("Reemplace los marcadores entre corchetes.")
print("Taller aprobado: ADR y contrato con límites verificables.")
```

6. Haga una revisión por pares: la persona revisora debe señalar un intercambio que el ADR reconoce y un fallo que el contrato trata. Actualice la decisión si la crítica revela una afirmación sin prueba.

## Evidencia esperada

- `adr-001.md` que compara ambas opciones y contiene una decisión, métrica y condición de revisión.
- `contrato-herramienta.md` que limita la herramienta a lectura y convierte la notificación en solicitud pendiente.
- Salida local: `Taller aprobado: ADR y contrato con límites verificables.`
- Comentario breve de revisión por pares, incluido bajo la sección `REVISION:` del ADR.

## Criterios de aceptación

- El ADR compara las dos opciones antes de elegir una y nombra una consecuencia concreta.
- El contrato define entrada, salida, permiso, duplicados y comportamiento ante fallo.
- Ninguna redacción autoriza que el agente envíe una notificación o cambie un sistema sin aprobación humana.
- La métrica permite revisar la decisión con evidencia, no con preferencia tecnológica.
- El verificador pasa y la revisión por pares identifica un trade-off real.

## Reflexión

¿Cuándo el costo adicional de un evento y un consumidor separado se justifica frente a un monolito modular? Explique cómo cambiaría su respuesta si aumentan las solicitudes pendientes, pero el equipo sigue siendo pequeño.

## Rúbrica (100 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Comparación contextual de estilos | 25 | Ambas opciones se contrastan con ASR y restricciones del caso. |
| ADR con decisión, consecuencias y revisión | 25 | La decisión humana es trazable y falsable mediante una métrica. |
| Contrato de herramienta y mínimo privilegio | 25 | Lectura limitada, aprobación humana y fallos/duplicados definidos. |
| Revisión crítica y transparencia sobre IA | 15 | Distingue recomendación asistida, juicio humano y crítica de pares. |
| Reproducibilidad local | 10 | Archivos completos y verificador ejecutado sin servicios externos. |
