# Módulo 01 · Fundamentos de arquitectura de software

> **Material pedagógico propio.** Primera unidad de profundización (Etapas B y C) de M01; no es una traducción de los documentos fuente. Usa una explicación original y no pretende cubrir todo M01.
>
> **Trazabilidad transparente.** Esta unidad se orienta principalmente por [`solution-architecture-fundamentals.md`](../../../solution-architecture/solution-architecture-fundamentals.md) y [`requirements-analysis.md`](../../../solution-architecture/requirements-analysis.md). El alcance completo de M01 también asigna `business-architecture.md`, `estimation-techniques.md`, `presales-architecture.md`, `architecture-modeling.md`, `technical-architecture.md`, `architecture-tools-practices.md`, `architecture-governance.md` y `architecture-assessment-maturity.md`; se trabajarán en unidades posteriores, no se declaran cubiertos aquí.

## 1. Pregunta introductoria

Una cooperativa ficticia de ahorro en Cuenca quiere que sus socios consulten el estado de una solicitud. ¿Cómo decidirías qué construir antes de escoger una base de datos, un framework o un servicio de IA?

## 2. Objetivos de aprendizaje

- Distinguir necesidad de negocio, requisito funcional, atributo de calidad y restricción.
- Redactar un escenario de calidad que se pueda comprobar.
- Identificar un requisito arquitectónicamente significativo (ASR, *Architecturally Significant Requirement*) y justificar una decisión inicial.

## 3. Prerrequisitos

Haber completado M00 o poder distinguir una consulta de una operación que cambia datos. Se trabaja con Markdown y Python estándar; no se requiere cuenta, red ni instalar dependencias.

## 4. Explicación sencilla

La arquitectura es una forma de organizar decisiones de alto impacto para que una solución responda a una necesidad real bajo límites reales. Primero se aclara el problema y cómo se sabrá si se resolvió; después se eligen componentes y tecnologías. Un requisito funcional dice qué debe hacer el sistema. Un atributo de calidad dice con qué nivel debe hacerlo. Una restricción limita las opciones disponibles.

## 5. Analogía

Antes de abrir una nueva ventanilla, una cooperativa define qué trámite atenderá, cuánto tiempo puede esperar una persona y qué documentos debe proteger. El mostrador, los turnos y el archivo son medios para cumplir esas condiciones; no son el punto de partida. Del mismo modo, una tecnología no sustituye la decisión sobre el servicio que se debe prestar.

## 6. Fundamentos técnicos

- **Necesidad de negocio:** reducir la incertidumbre de una persona que espera una solicitud.
- **Requisito funcional:** un socio autenticado puede consultar el estado de su solicitud.
- **Atributo de calidad:** bajo la carga definida, la consulta entrega una respuesta dentro de un límite medible.
- **Restricción:** el prototipo usa datos ficticios y no guarda información personal.
- **ASR:** requisito que afecta decisiones amplias, por ejemplo seguridad, disponibilidad o rendimiento; merece análisis y trazabilidad explícitos.
- **Escenario de calidad:** `fuente + estímulo + entorno + artefacto + respuesta + medida`. Ejemplo: «Cuando un socio autenticado consulta bajo carga normal, el servicio de estado responde en máximo 2 segundos en 95 de cada 100 solicitudes de prueba».

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'primaryColor': '#eef2ff', 'primaryTextColor': '#172554', 'primaryBorderColor': '#334155', 'lineColor': '#334155'}}}%%
flowchart LR
    S[Socio] --> P[Portal de consultas]
    P --> A[Verificación de identidad]
    P --> E[Servicio de estados]
    E --> D[(Datos ficticios de solicitudes)]
    R[Requisito: consultar estado] -. orienta .-> E
    Q[ASR: respuesta medible y datos protegidos] -. condiciona .-> P
    Q -. condiciona .-> E
```

## 8. Casos de uso

- Una cooperativa ficticia permite consultar si una solicitud está recibida, en revisión o resuelta, sin exponer la información de otro socio.
- Una universidad puede publicar el estado de una petición administrativa con una meta de disponibilidad durante matrícula.
- Un equipo interno puede identificar que «debe responder rápido» no es verificable hasta declarar carga, umbral y forma de medición.

Estos casos ilustran decisiones; no representan procesos ni datos de instituciones reales.

## 9. Ventajas y desventajas

| Práctica | Ventaja | Desventaja o costo |
|---|---|---|
| Aclarar requisitos antes de tecnología | Reduce decisiones guiadas por moda | Requiere conversar y documentar temprano |
| Escenarios de calidad medibles | Permiten verificar si se cumple una expectativa | Obligan a acordar condiciones de prueba |
| Priorizar ASR | Enfoca esfuerzo en decisiones de mayor impacto | Puede dejar detalles menores para iteraciones posteriores |
| Mantener trazabilidad | Facilita analizar cambios | Exige actualizar los enlaces entre necesidad, requisito y prueba |

## 10. Comparación con alternativas

| Enfoque | Cuándo puede servir | Límite frente a este enfoque |
|---|---|---|
| Elegir tecnología primero | Prototipo de aprendizaje acotado | Puede ocultar necesidad, restricción y criterio de éxito |
| Lista de funcionalidades sin medidas | Inventario inicial de ideas | No permite comprobar rendimiento, seguridad o disponibilidad |
| Requisito + escenario de calidad + ASR | Decisión con impacto transversal | Toma más preparación, pero deja evidencia evaluable |

## 11. Criterios de decisión arquitectónica

1. Nombra la necesidad y quién recibe el valor.
2. Separa función, atributo de calidad y restricción; no conviertas una preferencia tecnológica en requisito.
3. Marca como ASR lo que cambia límites, datos, riesgo, costo u operación de varios componentes.
4. Formula una medida y condiciones de prueba antes de afirmar que una calidad está cumplida.
5. Registra contexto, decisión, alternativa descartada, consecuencias y condición de revisión en un ADR (*Architecture Decision Record*).

## 12. Laboratorio práctico

**Objetivo:** producir y verificar, sin red ni dependencias, una propuesta mínima para el portal ficticio de consultas.

1. Crea un directorio vacío y un archivo `entrega.md` con estas cuatro líneas, reemplazando el texto entre corchetes: `NECESIDAD: [valor para el socio]`, `FUNCION: [acción y actor]`, `RESTRICCION: [límite]` y `ESCENARIO: Cuando [fuente] [estímulo] bajo [entorno], [artefacto] [respuesta] en [medida]`.
2. Añade `ASR: [requisito significativo y por qué afecta más de un componente]` y un ADR de cinco líneas: `CONTEXTO`, `DECISION`, `ALTERNATIVA`, `CONSECUENCIA` y `REVISION`.
3. Desde ese directorio, ejecuta este verificador local con Python 3 estándar:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path("entrega.md").read_text(encoding="utf-8")
requeridos = ("NECESIDAD:", "FUNCION:", "RESTRICCION:", "ESCENARIO:", "ASR:",
              "CONTEXTO:", "DECISION:", "ALTERNATIVA:", "CONSECUENCIA:", "REVISION:")
faltan = [etiqueta for etiqueta in requeridos if etiqueta not in texto]
if faltan:
    raise SystemExit("Faltan etiquetas: " + ", ".join(faltan))
if "[" in texto or "]" in texto:
    raise SystemExit("Reemplaza los marcadores entre corchetes.")
print("Verificación estructural aprobada: 10 etiquetas presentes.")
PY
```

**Entrega y criterio de verificación:** `entrega.md` y la salida exacta `Verificación estructural aprobada: 10 etiquetas presentes.`. El script verifica estructura, no demuestra que las decisiones sean adecuadas; esa justificación se evalúa aparte. No uses datos reales ni ejecutes consultas contra sistemas externos.

## 13. Errores frecuentes

- Escribir «debe ser rápido» sin umbral, carga ni método de medición.
- Llamar ASR a toda funcionalidad sin explicar su impacto arquitectónico.
- Elegir microservicios, nube o IA como si fueran requisitos del usuario.
- Confundir autenticación (verificar identidad) con autorización (permitir una acción).
- Presentar la salida estructural del laboratorio como evidencia de calidad en producción.

## 14. Evaluación formativa

Resuelve la [evaluación M01](evaluacion.md) después del laboratorio. Tiene escala de **100 puntos** y separa comprensión, aplicación, decisión y verificación. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si la cooperativa exige disponibilidad continua pero solo puede operar con un equipo pequeño, ¿qué evidencia pedirías para decidir entre simplificar el servicio, cambiar la meta o aumentar la capacidad? Explica qué intercambio aceptarías y cuál no.

## 16. Conclusiones

La arquitectura comienza con una necesidad y condiciones comprobables, no con una herramienta. Distinguir función, calidad y restricción permite reconocer ASR y dejar decisiones revisables. Esta unidad es la primera de M01; los demás documentos asignados al módulo requieren unidades posteriores.

## 17. Referencias verificables

- [Fuente de alcance: Solution Architecture Fundamentals](../../../solution-architecture/solution-architecture-fundamentals.md).
- [Fuente de alcance: Requirements Analysis](../../../solution-architecture/requirements-analysis.md).
- Diseño curricular y asignación de M01: `curriculo/diseno-curricular.md` (planificación del curso; esta unidad no pretende cubrir sus diez documentos fuente).
