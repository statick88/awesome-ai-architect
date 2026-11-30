# Evaluación M03 · System Design y sistemas distribuidos

Entrega `flujo.md` del laboratorio y tus respuestas sobre el caso ficticio. No uses datos reales.

1. **Comprensión (30 puntos).** Explica por qué un timeout de confirmación no demuestra que la matrícula no se registró. Distingue deadline, timeout e idempotencia.
2. **Aplicación (40 puntos).** Diseña la respuesta del portal cuando confirmación no responde. Incluye estado durable, clave de operación, reintento y una elección de consistencia para cupos.
3. **Decisión (20 puntos).** Justifica por qué el estado «pendiente» puede ser preferible a afirmar «confirmada». Declara una alternativa, consecuencia y señal medible de revisión.
4. **Laboratorio evaluable (10 puntos).** Entrega `flujo.md` y la salida del verificador. Indica qué no puede probar ese script.

Total: **100 puntos**. Se califica el tratamiento explícito de incertidumbre y los intercambios, no una tecnología específica.

## Autoevaluación antes de entregar

- Respondí cada apartado y respeté su puntaje.
- Justifiqué mis decisiones con evidencia del caso o del laboratorio.
- Diferencié lo que comprobé de lo que todavía debo validar.
- Mantuve el ejercicio local, ficticio y sin datos personales ni credenciales.
