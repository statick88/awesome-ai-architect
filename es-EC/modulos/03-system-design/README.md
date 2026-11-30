# Módulo 03 · System Design y sistemas distribuidos

> **Material pedagógico propio.** Unidad panorámica de profundización (Etapas B y C), escrita originalmente; no es una traducción ni cubre los 28 documentos fuente de M03.
>
> **Trazabilidad.** Introduce el módulo mediante [`distributed-systems-foundations.md`](../../../system-design/distributed-systems-foundations.md), [`state-and-service-boundaries.md`](../../../system-design/state-and-service-boundaries.md) y [`reliability-and-failure-design.md`](../../../system-design/reliability-and-failure-design.md). Los demás documentos asignados se reservan para unidades específicas.

## 1. Pregunta introductoria

Durante la matrícula ficticia de una universidad, ¿qué debe ocurrir si el portal acepta una solicitud pero el servicio de confirmaciones tarda demasiado en responder?

## 2. Objetivos de aprendizaje

- Identificar fallos parciales y distinguir un timeout de una operación que no ocurrió.
- Proponer límites de estado, plazo y respuesta degradada para un flujo distribuido.
- Justificar una elección de consistencia según el tipo de dato.

## 3. Prerrequisitos

Completar M01 y M02 o poder formular atributos de calidad y comparar estilos. Se requiere Markdown y Python 3 estándar; no se instala software ni se contacta un servicio externo.

## 4. Explicación sencilla

Un sistema distribuido tiene partes que se comunican por red. Una parte puede fallar mientras otra continúa, y desde fuera una espera agotada no revela si la otra parte recibió la solicitud. Por eso el diseño define plazo, reintento seguro, estado durable y una respuesta útil cuando una dependencia no está disponible.

## 5. Analogía

En una ruta interprovincial, que un bus no responda por radio no demuestra que no salió del terminal. La central registra el despacho, asigna un identificador y evita enviar dos buses para el mismo viaje. El pasajero recibe una actualización honesta en lugar de una certeza inventada.

## 6. Fundamentos técnicos

- **Fallo parcial:** una dependencia puede ser lenta, inaccesible o responder después del plazo.
- **Idempotencia:** repetir una solicitud con la misma clave no debe duplicar su efecto previsto.
- **Consistencia:** permisos y cupos requieren acuerdos más estrictos que una copia de lectura o una caché.
- **Estado durable:** el progreso de una solicitud se guarda fuera del proceso para recuperar tras un reinicio.
- **Deadline y timeout:** el plazo total limita la espera; cada llamada recibe un límite menor.
- **Degradación:** ante un fallo, informar estado pendiente o reintentar de forma segura puede ser preferible a bloquear todo.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    E[Estudiante] --> P[Portal]
    P --> S[Servicio de matrícula]
    S --> D[(Estado durable + clave)]
    S --> C[Servicio de confirmación]
    C -.timeout.-> S
    S -->|Pendiente, sin duplicar| P
    C -->|Confirmada| D
```

## 8. Casos de uso

- El portal ficticio registra una solicitud con una clave antes de pedir una confirmación externa.
- Una plataforma de entregas muestra «en actualización» en lugar de afirmar un estado no confirmado.
- Un sistema conserva permisos con mayor rigor que un catálogo que puede actualizarse unos segundos después.

Los casos no describen sistemas reales ni autorizan operaciones.

## 9. Ventajas y desventajas

| Decisión | Ventaja | Costo o límite |
|---|---|---|
| Estado durable con clave | Permite reanudar y evita duplicados | Requiere modelar estados y almacenamiento |
| Espera síncrona sin límite | Simple de dibujar | Puede agotar recursos y propagar caída |
| Reintento acotado | Recupera fallos transitorios | Sin idempotencia puede duplicar efectos |
| Consistencia fuerte | Protege decisiones sensibles | Puede aumentar latencia o indisponibilidad |

## 10. Comparación con alternativas

Para una confirmación no esencial, devolver «pendiente» y completar después puede preservar disponibilidad. Para asignar un cupo único, aceptar información desactualizada puede ser inaceptable. No existe una elección global: se compara el riesgo de dato viejo, espera y operación duplicada por cada tipo de estado.

## 11. Criterios de decisión arquitectónica

1. Dibuja cada salto de red y nombra quién es dueño de cada dato.
2. Define el plazo total, límite por llamada y qué respuesta ve la persona al vencerlo.
3. Decide si la operación se puede repetir; si sí, usa una clave y conserva el resultado asociado.
4. Clasifica el dato: permiso/cupo, progreso de solicitud o información de lectura; explica la garantía necesaria.
5. Registra una métrica y una condición de revisión, por ejemplo porcentaje de solicitudes pendientes que no se reconcilian.

## 12. Laboratorio práctico

1. Crea `flujo.md` con `ESTADO:`, `CLAVE:`, `PLAZO:`, `TIMEOUT:`, `RESPUESTA:`, `REINTENTO:`, `CONSISTENCIA:` y `REVISION:` para la matrícula ficticia.
2. Propón una respuesta cuando confirmación no responde antes del timeout y explica cómo impedirías una matrícula duplicada.
3. Ejecuta, desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('flujo.md').read_text(encoding='utf-8')
etiquetas = ('ESTADO:', 'CLAVE:', 'PLAZO:', 'TIMEOUT:', 'RESPUESTA:',
             'REINTENTO:', 'CONSISTENCIA:', 'REVISION:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 8 etiquetas presentes.')
PY
```

**Entrega y criterio:** `flujo.md` y la salida exacta. Esto comprueba la presencia de un plan; no simula una red ni prueba consistencia.

## 13. Errores frecuentes

- Interpretar un timeout como prueba de que no hubo efecto.
- Reintentar escrituras sin clave idempotente ni límite.
- Mantener estado solo en memoria del proceso.
- Aplicar la misma consistencia a permisos, cupos y contenido de lectura.

## 14. Evaluación formativa

Completa la [evaluación M03](evaluacion.md), de **100 puntos**, después del laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si reducir el plazo mejora la experiencia de espera pero produce más solicitudes «pendientes», ¿qué dato medirías antes de cambiar la política de reintentos?

## 16. Conclusiones

La distribución transforma incertidumbre de red en decisiones explícitas. Estado durable, límites de espera, repetición segura y garantías por tipo de dato reducen el daño sin prometer ausencia de fallos.

## 17. Referencias verificables

- [Fuente de alcance: Distributed Systems Foundations](../../../system-design/distributed-systems-foundations.md).
- [Fuente de alcance: State & Service Boundaries](../../../system-design/state-and-service-boundaries.md).
- [Fuente de alcance: Reliability & Failure Design](../../../system-design/reliability-and-failure-design.md).
- [Google SRE Book: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/).
- [AWS Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).
