# Módulo 05 · RAG y gestión del conocimiento

> **Material pedagógico propio.** Primera unidad panorámica e introductoria de profundización (Etapas B y C); no es una traducción.
>
> **Cobertura declarada:** introduce decisiones de RAG (*retrieval-augmented generation*, generación aumentada por recuperación), procedencia y retención. Se orienta por [`advanced-rag.md`](../../../ai-architecture-topics/advanced-rag.md), [`vector-stores-and-embeddings.md`](../../../ai-architecture-topics/vector-stores-and-embeddings.md), [`data-lakes-and-marts.md`](../../../ai-architecture-topics/data-lakes-and-marts.md), [`databases-for-ai.md`](../../../ai-architecture-topics/databases-for-ai.md), [`genetic-memory.md`](../../../ai-architecture-topics/genetic-memory.md) y [`data-scraping.md`](../../../ai-architecture-topics/data-scraping.md). No cubre su implementación, comparativas de proveedores, GraphRAG, feature stores ni extracción web; requieren unidades posteriores y autorización específica.

## 1. Pregunta introductoria

Una universidad ficticia de Loja quiere responder preguntas sobre becas usando documentos aprobados. ¿Cuándo basta una búsqueda con enlaces y cuándo se justifica añadir RAG?

## 2. Objetivos de aprendizaje

- Decidir si una consulta requiere recuperación, una respuesta estática o derivación humana.
- Diseñar un flujo mínimo que conserve fuente, vigencia y límites de acceso.
- Justificar una política inicial de retención y una prueba de recuperación antes de usar un modelo.

## 3. Prerrequisitos

Completar M03 y M04, o distinguir estado durable, evidencia y una salida probabilística. Se usa Markdown y Python 3 estándar, sin red, modelos, cuentas ni datos personales.

## 4. Explicación sencilla

RAG busca fragmentos autorizados antes de pedir a un modelo que redacte una respuesta. No vuelve verdadera una salida: la calidad depende de qué documento se admitió, cómo se dividió, cómo se recuperó y si se muestra la fuente. Para un conjunto pequeño y estable, una página con búsqueda convencional puede ser más simple y verificable.

## 5. Analogía

Una bibliotecaria no responde una norma de memoria: localiza la versión vigente, indica de dónde la obtuvo y reconoce cuando el archivo no alcanza. RAG cumple el papel de catálogo y selección; no reemplaza a la fuente oficial.

## 6. Fundamentos técnicos

- **Corpus autorizado:** documentos con propietario, permiso y fecha de vigencia conocidos.
- **Fragmento (*chunk*):** porción recuperable que conserva identificador, fuente y versión.
- **Embedding y almacén vectorial:** representación y búsqueda por similitud; complementan, no sustituyen, filtros de metadatos.
- **Metadatos y procedencia:** permiten filtrar por audiencia, fecha y fuente, y citar el resultado.
- **Evaluación:** casos con respuesta esperada, fuente esperada y casos donde se debe abstener.
- **Retención:** define qué conservar, revisar o eliminar; evita conocimiento obsoleto y acumulación innecesaria.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    D[Documento aprobado + versión] --> I[Fragmentar y registrar metadatos]
    I --> X[(Índice de recuperación)]
    Q[Pregunta] --> F[Filtro de permiso y vigencia]
    F --> X
    X --> C[Fragmentos con fuente]
    C --> R[Respuesta o abstención]
    R --> U[Persona usuaria: cita y fecha]
```

## 8. Casos de uso

- Consultar un reglamento ficticio de becas y devolver solo pasajes vigentes con enlace interno.
- Ayudar al personal a localizar procedimientos aprobados sin convertir la herramienta en autoridad decisora.
- Rechazar una pregunta sin fuente recuperada y derivarla al canal responsable.

## 9. Ventajas y desventajas

| Opción | Ventaja | Costo o límite |
|---|---|---|
| Página o búsqueda por palabras | Simple, auditable | Maneja peor variaciones de lenguaje |
| RAG mínimo con metadatos | Aporta contexto y trazabilidad | Requiere curación y evaluación |
| Recuperación compleja | Puede atender relaciones difíciles | Añade latencia, costo y más fallos |
| Memoria sin retención | Conserva historial | Expone datos obsoletos o innecesarios |

## 10. Comparación con alternativas

Una FAQ estática conviene cuando las preguntas y reglas cambian poco. La búsqueda por palabras es preferible si el vocabulario es exacto y el corpus es pequeño. RAG se justifica cuando el lenguaje varía y hay evidencia autorizada que recuperar; si no hay fuente suficiente, la alternativa segura es abstenerse o derivar, no completar con una afirmación plausible.

## 11. Criterios de decisión arquitectónica

1. Identifica propietario, licencia, audiencia y fecha de revisión de cada fuente.
2. Empieza con la recuperación más simple que pueda comparar contra casos definidos.
3. Exige que cada respuesta cite fragmento, documento y versión; sin evidencia, abstiene.
4. Separa datos transaccionales de índices de búsqueda y limita acceso por metadatos.
5. Define retención, eliminación y señal de revisión, como una fuente vencida o una cita ausente.

## 12. Laboratorio práctico

**Objetivo:** diseñar un RAG ficticio y verificable, no conectarse a un modelo ni recolectar sitios.

1. Crea `plan-rag.md` con `CASO:`, `FUENTE:`, `VERSION:`, `PERMISO:`, `FRAGMENTO:`, `FILTRO:`, `CITA:`, `ABSTENCION:`, `RETENCION:` y `EVALUACION:`. Usa únicamente el reglamento ficticio de becas.
2. Declara una pregunta, la fuente y versión que aceptarías, una condición para abstenerte y dos casos de evaluación: uno recuperable y uno sin fuente.
3. Ejecuta en ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('plan-rag.md').read_text(encoding='utf-8')
etiquetas = ('CASO:', 'FUENTE:', 'VERSION:', 'PERMISO:', 'FRAGMENTO:',
             'FILTRO:', 'CITA:', 'ABSTENCION:', 'RETENCION:', 'EVALUACION:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 10 etiquetas presentes.')
PY
```

**Entrega:** `plan-rag.md` y la salida indicada. El script solo revisa estructura; no prueba relevancia, permisos, sesgo ni exactitud de una respuesta.

## 13. Errores frecuentes

- Indexar documentos sin conocer permiso, propietario o vigencia.
- Presentar similitud como prueba de verdad.
- Omitir la cita o mezclar fuentes de audiencias distintas.
- Conservar recuerdos indefinidamente sin política de revisión o eliminación.
- Hacer extracción automatizada sin revisar reglas del sitio y licencia.

## 14. Evaluación formativa

Completa la [evaluación M05](evaluacion.md), de **100 puntos**, después del laboratorio. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si la respuesta parece útil pero la única fuente recuperada está vencida, ¿qué debe hacer el sistema y qué evidencia permitiría volver a responder?

## 16. Conclusiones

RAG es una decisión de recuperación gobernada por fuentes, permisos, vigencia y evaluación, no un atajo para afirmar conocimiento. Esta unidad introductoria cubre el flujo mínimo y sus límites; no acredita una implementación productiva.

## 17. Referencias verificables

- [Fuentes de alcance M05: Advanced RAG](../../../ai-architecture-topics/advanced-rag.md), [Vector Stores & Embeddings](../../../ai-architecture-topics/vector-stores-and-embeddings.md), [Data Lakes & Marts](../../../ai-architecture-topics/data-lakes-and-marts.md), [Databases for AI](../../../ai-architecture-topics/databases-for-ai.md), [Genetic Memory](../../../ai-architecture-topics/genetic-memory.md) y [Data Scraping Guidelines](../../../ai-architecture-topics/data-scraping.md).
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) — gestión de riesgos de IA.
- [W3C PROV](https://www.w3.org/TR/prov-overview/) — procedencia de información.
