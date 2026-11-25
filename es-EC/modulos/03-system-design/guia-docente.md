# Guía docente M03 · Rúbrica y soluciones

Documento separado de la evaluación destinada al estudiante. Se aceptan formulaciones equivalentes que no conviertan un timeout en certeza.

| Criterio | Puntos | Evidencia esperada |
|---|---:|---|
| Comprensión | 30 | Explica efecto ambiguo tras timeout (10); deadline como presupuesto total y timeout como límite de llamada (10); idempotencia para repetir sin duplicar efecto (10). |
| Aplicación | 40 | Estado durable y clave (12); respuesta pendiente o consulta de estado (10); reintento acotado y seguro (8); justifica garantía más estricta para cupos (10). |
| Decisión | 20 | Preferencia razonada por no afirmar una confirmación desconocida (8); alternativa explícita (4); consecuencia (4); métrica o umbral de revisión (4). |
| Laboratorio evaluable | 10 | Ocho etiquetas sin marcadores (5); reconoce que no prueba red, recuperación ni consistencia (5). |

**Solución orientativa:** el portal registra una operación con clave, intenta confirmar dentro de un límite menor que el plazo total y, si no obtiene evidencia, comunica «pendiente» con posibilidad de consultar luego. Un reintento usa la misma clave. Para cupos, aceptar dos asignaciones por una lectura atrasada puede ser más dañino que esperar; la garantía exacta debe declararse y probarse.
