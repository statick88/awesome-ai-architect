# Módulo 09 · Infraestructura y escalabilidad

> **Material pedagógico propio (es-EC).** Unidad panorámica introductoria de las etapas A/C; no es traducción de los ocho documentos asignados. Presenta decisiones iniciales y remite a las lecturas fuente para profundizar. No declara precios, rendimiento ni compatibilidad de proveedores: estos deben medirse en el contexto real.

## 1. Pregunta introductoria

Un portal ficticio de matrícula concentra solicitudes al iniciar el semestre. ¿Qué evidencia permitiría decidir entre mantener una instancia sencilla, usar un servicio administrado o diseñar escalamiento, sin comprar capacidad por intuición?

## 2. Objetivos de aprendizaje

- Formular una decisión de capacidad que relacione demanda esperada, objetivo de servicio, costo y riesgo de interrupción.
- Comparar una opción administrada y una autogestionada usando supuestos explícitos, no marcas ni promesas de rendimiento.
- Definir una señal observable que obligue a revisar la decisión de escalabilidad.

## 3. Prerrequisitos

Haber completado M03 o poder explicar cliente, servicio, base de datos y latencia. No se requiere cuenta cloud, GPU, contenedor ni datos reales; el laboratorio usa Markdown y Python 3 estándar.

## 4. Explicación sencilla

Infraestructura es el conjunto de recursos que permiten ejecutar un servicio: cómputo, red, almacenamiento y operación. Escalabilidad es la capacidad de sostener una demanda definida al agregar, quitar u optimizar recursos. No equivale a «usar la nube»: empieza por conocer la carga, el límite aceptable y qué ocurre si un componente no responde.

## 5. Analogía

Una ventanilla universitaria puede atender con una persona en un día normal y habilitar otra en matrícula. Abrir diez ventanillas todo el año desperdicia recursos; no abrir ninguna adicional deja filas. El horario, el número de trámites y el tiempo de espera son evidencia para decidir, no el tamaño del edificio.

## 6. Fundamentos técnicos

- **Carga:** solicitudes, trabajo por solicitud y concurrencia durante un intervalo definido.
- **SLO (service level objective):** objetivo medible, por ejemplo una latencia máxima para una proporción acordada de solicitudes; no es una garantía absoluta.
- **Escalamiento horizontal:** agregar réplicas; requiere repartir tráfico y tratar el estado con cuidado.
- **Escalamiento vertical:** aumentar recursos de una instancia; es simple, pero conserva un límite físico y operativo.
- **Servicio administrado:** traslada parte de la operación al proveedor, sin transferir la responsabilidad por datos, configuración, costo ni continuidad.
- **Para IA:** el modelo, el tamaño de entrada, el agrupamiento de solicitudes y la aceleración son variables de capacidad que se evalúan junto con calidad y costo.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    U[Estudiantes] --> B[Balanceador]
    B --> A1[Servicio réplica A]
    B --> A2[Servicio réplica B]
    A1 --> D[Datos administrados]
    A2 --> D
    A1 --> O[Métricas y trazas]
    A2 --> O
    O --> R[Regla de revisión]
    R -. evidencia .-> B
```

## 8. Casos de uso

- Un sistema ficticio de matrícula prepara capacidad temporal para una ventana conocida y conserva una página de espera segura si se supera el límite.
- Un servicio de documentos distribuye contenido estático y mide solicitudes antes de cambiar su topología.
- Una aplicación de IA compara una opción de inferencia administrada con una propia solo después de fijar casos, latencia, calidad y presupuesto.

## 9. Ventajas y desventajas

| Decisión | Ventaja | Límite o costo |
|---|---|---|
| Una instancia con límite de admisión | Poca complejidad inicial | Puede no sostener picos o fallas |
| Réplicas y balanceo | Aísla mejor la demanda y fallas | Añade coordinación, observabilidad y estado compartido |
| Servicio administrado | Reduce carga operativa | Impone límites, dependencia y modelo de costos |
| Infraestructura propia | Mayor control | Exige capacidad operativa, recuperación y mantenimiento |

## 10. Comparación con alternativas

Antes de escalar, compara reducir trabajo por solicitud, usar caché para contenido seguro y estático, escalamiento vertical o admitir una cola con comunicación clara. Para IA, también compara un modelo más pequeño, un límite de entrada o procesamiento diferido. Una arquitectura multicloud no es una alternativa automática: solo se justifica con requisitos comprobables que compensen su complejidad.

## 11. Criterios de decisión arquitectónica

1. Define la carga, el horizonte de tiempo y los supuestos que aún no conoces.
2. Fija SLO, límite de gasto y consecuencia de degradar o rechazar trabajo.
3. Identifica estado, datos sensibles y dependencias que impedirían añadir réplicas.
4. Elige la alternativa más simple que cumpla los límites y asigna responsables operativos.
5. Registra métrica, umbral y fecha o evento de revisión en un ADR.

## 12. Laboratorio práctico

Crea `decision-capacidad.md` para el portal ficticio con estas ocho etiquetas: `CARGA:`, `SLO:`, `PRESUPUESTO:`, `ESTADO:`, `OPCION:`, `RIESGO:`, `METRICA:` y `REVISION:`. Elige una de estas opciones: **instancia limitada**, **réplicas con balanceador** o **servicio administrado**. Declara un supuesto por verificar; no uses datos de estudiantes ni crees recursos cloud.

Ejecuta en el mismo directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('decision-capacidad.md').read_text(encoding='utf-8')
etiquetas = ('CARGA:', 'SLO:', 'PRESUPUESTO:', 'ESTADO:', 'OPCION:',
             'RIESGO:', 'METRICA:', 'REVISION:')
faltan = [e for e in etiquetas if e not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 8 etiquetas presentes.')
PY
```

**Entrega y verificación:** `decision-capacidad.md` y la salida exacta. El script comprueba estructura, no estima capacidad, seguridad, costo ni disponibilidad.

## 13. Errores frecuentes

- Escalar sin carga ni SLO definidos.
- Confundir alta disponibilidad con capacidad ilimitada.
- Guardar sesión o datos mutables en una réplica sin definir consistencia.
- Presentar una cifra de proveedor o un benchmark ajeno como resultado local.
- Suponer que un servicio administrado elimina la responsabilidad de configuración y acceso.

## 14. Evaluación formativa

Resuelve la [evaluación M09](evaluacion.md), de **100 puntos**, tras completar el laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si la matrícula tiene un pico predecible de dos días, ¿qué evidencia te haría preferir una capacidad temporal frente a rediseñar todo el sistema? ¿Qué riesgo seguiría sin resolver el escalamiento?

## 16. Conclusiones

Escalar es una decisión con límites explícitos de demanda, servicio, costo y operación. La opción más compleja no es necesariamente más resiliente; debe demostrar por qué reduce un riesgo relevante y cómo se comprobará.

## 17. Referencias verificables

- [Lectura fuente: Cloud Infrastructure](../../../solution-architecture/cloud-infrastructure.md).
- [Lectura fuente: Inference Infrastructure](../../../ai-architecture-topics/inference-infrastructure.md).
- [Lectura fuente: Serving & Scaling](../../../ai-architecture-topics/serving-and-scaling.md).
- [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html).
- [Google Cloud Architecture Framework: reliability](https://cloud.google.com/architecture/framework/reliability).
