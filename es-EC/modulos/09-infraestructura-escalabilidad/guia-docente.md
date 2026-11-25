# Guía docente M09 · Rúbrica y solución orientativa

Documento separado de la evaluación destinada al estudiante. Se aceptan decisiones distintas si declaran supuestos, límites, riesgo residual y una revisión comprobable.

| Criterio | Puntos | Evidencia esperada |
|---|---:|---|
| Comprensión | 30 | Carga y SLO definidos como medidas (10); diferencia escalamiento horizontal (10); reconoce que estado y costo requieren diseño y medición propios (10). |
| Aplicación | 40 | Supuestos de demanda y servicio (10); opción justificada (10); estado identificado y tratado o limitado (10); respuesta segura ante límite, como cola, degradación o rechazo explicado (10). |
| Decisión | 20 | Alternativa comparable (5); métrica y umbral (5); condición de revisión (5); riesgo residual explícito (5). |
| Laboratorio evaluable | 10 | Ocho etiquetas sin marcadores (5); reconoce que el script no mide capacidad, disponibilidad, costo ni seguridad (5). |

**Solución orientativa:** para un pico conocido, una propuesta puede usar réplicas detrás de un balanceador con un límite de admisión y una página de espera. Declara que la sesión no se guarda en memoria local de cada réplica, o limita el alcance a una consulta sin sesión. La métrica puede ser solicitudes aceptadas y latencia durante una ventana definida; el umbral y el valor se deben establecer con evidencia posterior, no inventarse. La revisión ocurre antes de la siguiente matrícula o si la carga observada supera el supuesto. Esta no es una recomendación de producción.
