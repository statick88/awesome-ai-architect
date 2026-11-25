# Guía docente M01 · Rúbrica y soluciones

Documento separado de la evaluación del estudiante. Admite formulaciones equivalentes si mantienen el caso ficticio, una medición verificable y una justificación coherente.

| Criterio | Puntos | Evidencia esperada |
|---|---:|---|
| Comprensión | 30 | a) requisito funcional: permite consultar el estado (10); b) atributo de calidad con medida y carga (10); c) restricción de datos (10). |
| Aplicación | 40 | Escenario con fuente, estímulo, entorno, artefacto, respuesta y medida (24); ASR identificado (8); explica impacto en al menos dos partes, por ejemplo portal y servicio de estados (8). |
| Decisión | 20 | Contexto y decisión de usar datos ficticios (5); comparación explícita con datos reales (5); consecuencia, como menor realismo pero menor exposición (5); condición comprobable de revisión, como autorización documentada y controles definidos antes de cambiar (5). |
| Laboratorio evaluable | 10 | `entrega.md` tiene las diez etiquetas y no deja marcadores (5); la explicación distingue la verificación estructural de la validación arquitectónica o de producción (5). |

**Soluciones orientativas:**

- «El socio puede consultar...» expresa comportamiento, por eso es funcional. «95 de cada 100...» define cómo debe rendir con condiciones y medida, por eso es un atributo de calidad. «No guarda datos personales» limita una opción, por eso es una restricción.
- Un ASR admisible es proteger datos de las consultas: condiciona el portal (identidad y presentación) y el servicio de estados (control de acceso y respuesta). También es admisible el objetivo de respuesta medible si la explicación vincula al menos dos componentes.
- El verificador no mide latencia, seguridad, disponibilidad ni corrección del análisis; solo confirma que la entrega contiene la estructura solicitada y que no conserva los marcadores.
