# Guía docente M02 · Rúbrica y soluciones

Documento separado de la evaluación destinada al estudiante. Se aceptan decisiones distintas si describen los intercambios y controles coherentes.

| Criterio | Puntos | Evidencia esperada |
|---|---:|---|
| Comprensión | 30 | Monolito modular como estilo (10); evento como interacción asíncrona (10); reintento como táctica que requiere límites e idempotencia (10). |
| Aplicación | 40 | Compara bloqueo/acoplamiento de la llamada y desacoplamiento/retraso del evento (16); explica degradación ante bodega caída (12); identifica deduplicación o consumidor idempotente (12). |
| Decisión | 20 | Contexto y atributo (5); decisión justificada (5); alternativa explícita (5); consecuencia y revisión medible (5). |
| Laboratorio evaluable | 10 | Ocho etiquetas sin marcadores (5); diferencia verificación estructural de evidencia de operación (5). |

**Solución orientativa:** para no bloquear la confirmación, un monolito modular puede registrar el pedido y emitir `Pedido confirmado`; bodega procesa después. Si el consumidor recibe dos veces el mismo identificador, debe evitar registrar dos preparaciones. El laboratorio no prueba entrega, latencia ni recuperación: esas propiedades requieren una implementación y pruebas controladas.
