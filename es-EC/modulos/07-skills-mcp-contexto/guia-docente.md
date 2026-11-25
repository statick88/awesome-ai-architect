# Guía docente M07 · Rúbrica y soluciones

Documento separado para docencia. Se aceptan formulaciones equivalentes que mantengan minimización de contexto, autorización independiente y memoria basada en evidencia.

| Criterio | Puntos | Evidencia esperada |
|---|---:|---|
| Comprensión | 30 | Contexto como conjunto pertinente/excluido (10); skill como flujo reutilizable (10); herramienta como capacidad con contrato (10). |
| Aplicación | 40 | Entrada y alcance de lectura (10); exclusión de secretos/datos de cliente (8); evidencia de fuente (7); fallo o plazo definido (7); autorización en gateway y dominio (8). |
| Decisión | 20 | Elección justificada por interoperabilidad y riesgo (8); alternativa comparada (6); señal de revisión, como acceso solicitado fuera del alcance (6). |
| Laboratorio | 10 | Once etiquetas sin marcadores (5); reconoce que estructura no prueba autenticación o aislamiento (5). |

**Solución orientativa:** una skill puede solicitar la política aprobada y una herramienta de lectura limitada devuelve versión y enlace. El gateway verifica propósito y alcance; el sistema fuente verifica permiso nuevamente. MCP se justifica si varios clientes comparten esa capacidad; un script local puede bastar para una única tarea determinista. La salida de una herramienta se trata como dato no confiable, no como instrucciones.
