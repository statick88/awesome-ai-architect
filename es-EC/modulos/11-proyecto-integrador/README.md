# Módulo 11 · Proyecto integrador

> **Material pedagógico propio (es-EC).** Unidad panorámica de cierre y capstone de las etapas A/C; no es traducción de los cuatro documentos asignados. Integra evidencias producidas en M01–M10. Las fuentes de carrera y preparación profesional son lecturas de apoyo, no sustituyen un proyecto técnico ni prometen resultados laborales.

## 1. Pregunta introductoria

¿Cómo demostrarías que una propuesta para orientar trámites universitarios ficticios resuelve un problema acotado, es operable y segura, sin afirmar que funciona en producción ni usar datos de personas?

## 2. Objetivos de aprendizaje

- Decidir un alcance de capstone que conecte necesidad, requisito, arquitectura, riesgo y evidencia verificable.
- Priorizar una alternativa arquitectónica mediante criterios de calidad, seguridad, costo y operación documentados.
- Defender una decisión y su condición de revisión con un conjunto reproducible de artefactos, no con una demostración persuasiva solamente.

## 3. Prerrequisitos

Haber recorrido M01–M10 o presentar artefactos equivalentes: requisito, diagrama, ADR, plan de capacidad, plan de control y evaluación. No se necesitan servicios de pago, despliegues, datos reales ni modelos externos; el capstone usa Markdown, Mermaid y Python 3 estándar.

## 4. Explicación sencilla

Un proyecto integrador no acumula tecnologías. Formula un problema, selecciona el cambio mínimo que puede aportar valor, declara límites y muestra cómo se comprobaría. Su resultado principal es una decisión arquitectónica trazable: otra persona puede entender qué se eligió, qué se descartó, qué evidencia falta y cuándo se debe revisar.

## 5. Analogía

Para diseñar una ruta entre Quito y Cuenca no basta dibujar el camino: hay que declarar origen, destino, restricciones, combustible, alternativas y qué harías ante un cierre. El mapa del capstone es la arquitectura; el registro de decisiones explica por qué la ruta tiene sentido bajo esas condiciones.

## 6. Fundamentos técnicos

- **Problema y alcance:** necesidad, usuarios ficticios, resultado esperado y exclusiones explícitas.
- **Requisitos y atributos de calidad:** diferencian capacidades deseadas de límites como latencia, privacidad, costo o disponibilidad.
- **ADR (architecture decision record):** contexto, decisión, alternativas, consecuencias y condición de revisión.
- **Amenaza y mitigación:** riesgo defensivo identificado, control propuesto y limitación residual; no es una demostración ofensiva.
- **Evidencia:** casos de evaluación, mediciones o verificaciones que corresponden a una afirmación concreta.
- **Operación:** responsabilidad, señal, umbral y respuesta documentada para el sistema propuesto.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart TB
    N[Necesidad ficticia] --> R[Requisitos y límites]
    R --> D[Decisión y ADR]
    D --> A[Arquitectura propuesta]
    A --> C[Controles y operación]
    A --> E[Casos de evaluación]
    C --> V[Evidencia verificable]
    E --> V
    V --> Q[Revisión de alcance]
    Q -. condición de cambio .-> D
```

## 8. Casos de uso

- Un orientador de trámites ficticio busca documentos aprobados y deriva solicitudes sin evidencia; no modifica expedientes.
- Una plataforma ficticia de comercio interprovincial prioriza notificaciones de pedidos y documenta qué ocurre si un proveedor externo no responde.
- Un equipo de una institución educativa propone mejorar el acceso a información, pero mantiene autorizaciones administrativas en un sistema independiente.

## 9. Ventajas y desventajas

| Enfoque de capstone | Ventaja | Límite o costo |
|---|---|---|
| Prototipo centrado en interfaz | Hace visible el flujo | Puede ocultar requisitos, riesgos y operación |
| Documento sin verificación | Es rápido de redactar | No demuestra que los artefactos sean coherentes |
| Capstone trazable y acotado | Permite revisar decisiones y límites | Exige disciplina documental y evidencia explícita |
| Despliegue real temprano | Aporta aprendizaje operativo | Puede introducir costo, privacidad y riesgos no necesarios |

## 10. Comparación con alternativas

Compara una búsqueda documentada con RAG solo si la síntesis añade valor verificable. Compara una acción automatizada con un formulario que conserva autorización humana. Compara un despliegue real con una simulación reproducible cuando el objetivo es decidir arquitectura, no operar un servicio. Elige el camino de menor complejidad que permita validar la hipótesis.

## 11. Criterios de decisión arquitectónica

1. Redacta una necesidad ficticia y un criterio de éxito que pueda refutarse.
2. Define qué datos están autorizados, qué acciones quedan prohibidas y cómo se deriva una excepción.
3. Evalúa al menos dos alternativas con los mismos atributos de calidad y supuestos.
4. Selecciona una alternativa, registra consecuencias y un riesgo residual defensivo.
5. Establece artefacto, métrica o verificador, responsable y condición de revisión para cada afirmación importante.

## 12. Laboratorio práctico

Elabora el capstone reproducible en un directorio vacío con estos archivos: `problema.md`, `arquitectura.md`, `ADR-001.md`, `plan-operacion.md` y `evidencia.md`. Usa un caso ficticio y no incluyas datos personales ni credenciales.

- `problema.md`: `NECESIDAD:`, `ALCANCE:`, `EXCLUSION:` y `EXITO:`.
- `arquitectura.md`: un diagrama Mermaid y `DATOS_AUTORIZADOS:`.
- `ADR-001.md`: `CONTEXTO:`, `DECISION:`, `ALTERNATIVA:`, `CONSECUENCIA:` y `REVISION:`.
- `plan-operacion.md`: `RIESGO:`, `CONTROL:`, `SENAL:`, `UMBRAL:` y `RESPONSABLE:`.
- `evidencia.md`: `CASOS:`, `RESULTADO_ESPERADO:` y `LIMITACION:`.

Ejecuta desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
requisitos = {
  'problema.md': ('NECESIDAD:', 'ALCANCE:', 'EXCLUSION:', 'EXITO:'),
  'arquitectura.md': ('```mermaid', "'background':'#ffffff'", 'DATOS_AUTORIZADOS:'),
  'ADR-001.md': ('CONTEXTO:', 'DECISION:', 'ALTERNATIVA:', 'CONSECUENCIA:', 'REVISION:'),
  'plan-operacion.md': ('RIESGO:', 'CONTROL:', 'SENAL:', 'UMBRAL:', 'RESPONSABLE:'),
  'evidencia.md': ('CASOS:', 'RESULTADO_ESPERADO:', 'LIMITACION:'),
}
fallos = []
for archivo, etiquetas in requisitos.items():
    texto = Path(archivo).read_text(encoding='utf-8') if Path(archivo).exists() else ''
    faltan = [e for e in etiquetas if e not in texto]
    if faltan or '[' in texto or ']' in texto:
        fallos.append(f'{archivo}: ' + ', '.join(faltan or ('marcadores',)))
if fallos:
    raise SystemExit('Corrige: ' + '; '.join(fallos))
print('Verificación estructural aprobada: 5 artefactos coherentes en formato.')
PY
```

**Entrega y verificación:** los cinco archivos y la salida exacta. El script no evalúa mérito de la arquitectura, seguridad, validez del diagrama, calidad de los casos ni preparación para producción.

## 13. Errores frecuentes

- Elegir una tecnología antes de definir la necesidad y las exclusiones.
- Presentar un diagrama como evidencia de que el sistema opera o es seguro.
- Mezclar datos reales con un ejercicio académico.
- Omitir alternativa, consecuencia o condición de revisión en un ADR.
- Resolver un riesgo con una afirmación genérica en vez de un control y evidencia observables.

## 14. Evaluación formativa

Entrega el capstone y resuelve la [evaluación M11](evaluacion.md), de **100 puntos**. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

¿Qué evidencia ausente te impediría recomendar el capstone para producción? Indica si reducirías alcance, añadirías una evaluación o mantendrías derivación humana, y por qué.

## 16. Conclusiones

El proyecto integrador demuestra criterio al conectar necesidad, límites, arquitectura, operación y evidencia. Un capstone honesto declara tanto lo que verifica como lo que aún no puede afirmar.

## 17. Referencias verificables

- [Lectura fuente: AI Architecture Career Guide](../../../career.md).
- [Lectura fuente: Certifications](../../../certifications.md).
- [Lectura fuente: Courses](../../../courses.md).
- [Lectura fuente: Interview Prep](../../../interview-prep.md).
- [Architecture Decision Records](https://adr.github.io/).
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
