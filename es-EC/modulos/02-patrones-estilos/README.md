# Módulo 02 · Patrones y estilos arquitectónicos

> **Material pedagógico propio.** Unidad panorámica de profundización (Etapas B y C), escrita originalmente para esta academia; no es una traducción ni declara cubrir los seis documentos asignados a M02.
>
> **Trazabilidad.** Orientada por [`architectural-patterns-styles.md`](../../../solution-architecture/architectural-patterns-styles.md), [`clean-architecture.md`](../../../solution-architecture/clean-architecture.md), [`quality-attributes.md`](../../../solution-architecture/quality-attributes.md), [`architecture-decision-records.md`](../../../solution-architecture/architecture-decision-records.md), [`ai-architecture-patterns.md`](../../../ai-architecture-topics/ai-architecture-patterns.md) y [`ai-workflow-automation.md`](../../../ai-architecture-topics/ai-workflow-automation.md). Las unidades posteriores tratan su cobertura detallada.

> **Sobre el audio de repaso (5:20).** El monolito modular es un punto de partida para la tienda ficticia del episodio, no una recomendación universal. Una llamada síncrona puede ser adecuada si se necesita una respuesta inmediata y la dependencia cumple el presupuesto de latencia. La mensajería asíncrona desacopla los tiempos, pero obliga a decidir cómo gestionar duplicados, pérdida, orden y trazabilidad. Usa el laboratorio para comparar las opciones con evidencia. El audio se generó con NotebookLM.

## 1. Pregunta introductoria

Una tienda ficticia que entrega productos entre Quito y Guayaquil necesita confirmar pedidos y avisar a bodega. ¿Conviene separar servicios, publicar eventos o conservar una aplicación modular única?

## 2. Objetivos de aprendizaje

- Diferenciar estilo arquitectónico, patrón y táctica.
- Comparar monolito modular, capas y comunicación por eventos ante un caso concreto.
- Registrar una selección y sus intercambios en un ADR.

## 3. Prerrequisitos

Completar M01 o poder formular un requisito, un atributo de calidad y una restricción medibles. Se usa Markdown y Python 3 estándar, sin cuentas, red ni dependencias.

## 4. Explicación sencilla

Un estilo organiza responsabilidades a gran escala; un patrón resuelve una situación que se repite dentro de esa organización; una táctica apunta a una cualidad particular. No son recetas obligatorias. Para una operación pequeña, separar cada parte en servicios puede añadir más coordinación que valor.

## 5. Analogía

Una feria tiene puestos con tareas claras. Un solo recinto con puestos bien señalizados se parece a un monolito modular; abrir sucursales conectadas por mensajeros se parece a servicios y eventos. Los mensajeros ayudan cuando hay distancia o mucho trabajo, pero también pueden perderse o llegar tarde.

## 6. Fundamentos técnicos

- **Monolito modular:** un despliegue con límites internos explícitos; reduce operaciones distribuidas.
- **Capas:** presentación, aplicación y datos separan responsabilidades, aunque no reemplazan límites de dominio.
- **Eventos:** un productor anuncia un hecho y consumidores reaccionan; reducen acoplamiento temporal, pero exigen tratar duplicados y orden.
- **Clean Architecture:** las dependencias apuntan hacia reglas de negocio e interfaces; infraestructura queda como detalle externo.
- **ADR:** conserva contexto, alternativa, decisión, consecuencias y condición de revisión.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    C[Cliente] --> P[Pedidos: módulo de aplicación]
    P --> R[Reglas de pedido]
    P --> D[(Registro de pedidos)]
    P --> E[Evento Pedido confirmado]
    E --> B[Notificación a bodega]
    A[ADR: monolito modular + evento] -.justifica.-> P
```

## 8. Casos de uso

- Una tienda ficticia confirma un pedido y comunica la novedad a bodega sin compartir su base de datos.
- Un sistema universitario con pocas integraciones puede iniciar como módulos dentro de un despliegue.
- Un flujo de procesamiento por etapas puede usar una tubería cuando cada etapa tiene entrada, salida y fallo identificables.

Son ejemplos didácticos, no diseños de instituciones reales.

## 9. Ventajas y desventajas

| Opción | Ventaja | Costo o riesgo |
|---|---|---|
| Monolito modular | Despliegue y depuración iniciales simples | Los límites se erosionan si no se hacen cumplir |
| Capas | Vocabulario claro para responsabilidades | Puede producir dependencias rígidas |
| Eventos | Desacopla al productor de consumidores | Duplicados, retrasos y consistencia posterior |
| Servicios separados | Escalado y despliegue independientes | Red, observabilidad y contratos adicionales |

## 10. Comparación con alternativas

No se compara «moderno» contra «antiguo», sino condiciones. Si un equipo pequeño entrega una capacidad y no requiere escalarla por separado, un monolito modular es una alternativa comprobable. Si bodega debe reaccionar sin bloquear la confirmación, un evento puede estar justificado. Una llamada síncrona da una respuesta inmediata, pero acopla disponibilidad entre las partes.

## 11. Criterios de decisión arquitectónica

1. Enumera responsabilidades, datos que poseen y cambios esperados.
2. Declara el atributo prioritario y una medida; por ejemplo, no bloquear la confirmación ante una notificación lenta.
3. Selecciona el límite más simple que preserve propiedad de datos y prueba independiente.
4. Para cada evento, define emisor, consumidor, efecto ante duplicado y observación del fallo.
5. Registra alternativa descartada, consecuencia y señal que obligaría a revisar la decisión.

## 12. Laboratorio práctico

1. Crea un directorio vacío y `decision.md` con: `CONTEXTO:`, `ATRIBUTO:`, `ESTILO:`, `ALTERNATIVA:`, `EVENTO:`, `DUPLICADO:`, `CONSECUENCIA:` y `REVISION:`. Usa únicamente el caso ficticio de la tienda.
2. Decide entre un monolito modular con evento de notificación o una llamada síncrona; explica qué pasa si la notificación falla o llega dos veces.
3. Ejecuta este verificador local desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('decision.md').read_text(encoding='utf-8')
etiquetas = ('CONTEXTO:', 'ATRIBUTO:', 'ESTILO:', 'ALTERNATIVA:', 'EVENTO:',
             'DUPLICADO:', 'CONSECUENCIA:', 'REVISION:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 8 etiquetas presentes.')
PY
```

**Entrega y criterio:** `decision.md` y la salida indicada. El script comprueba estructura, no demuestra que el estilo sea correcto para producción.

## 13. Errores frecuentes

- Llamar patrón a una tecnología o elegirlo por popularidad.
- Convertir módulos en servicios antes de tener límites, propietarios o necesidad de escalado independiente.
- Publicar un evento sin prever duplicados, retrasos ni trazabilidad.
- Usar un ADR para afirmar una conclusión sin comparar una alternativa.

## 14. Evaluación formativa

Resuelve la [evaluación M02](evaluacion.md), de **100 puntos**, tras el laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

¿Qué evidencia te haría dividir el módulo de bodega en un servicio separado, y qué evidencia te haría mantenerlo dentro del mismo despliegue?

## 16. Conclusiones

Los patrones expresan intercambios, no niveles de madurez. Empieza con límites comprensibles, mide la cualidad que importa y registra qué observación justificaría cambiar el diseño.

## 17. Referencias verificables

- [Fuente de alcance: Architectural Patterns and Styles](../../../solution-architecture/architectural-patterns-styles.md).
- [Fuente de alcance: Clean Architecture](../../../solution-architecture/clean-architecture.md).
- [Fuente de alcance: Architecture Decision Records](../../../solution-architecture/architecture-decision-records.md).
- [Microsoft Learn: Event-driven architecture style](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven).
- [SEI: Quality Attribute Workshop](https://insights.sei.cmu.edu/library/quality-attribute-workshop-qaw-third-edition/).
