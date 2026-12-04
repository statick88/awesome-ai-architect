---
title: "RAG avanzado"
summary: "Mejora la precisión de la generación aumentada por recuperación con reranking, búsqueda multi-hop y bucles de retroalimentación"
---

# RAG avanzado

> Cree sistemas RAG que vayan más allá de la búsqueda vectorial básica mediante pipelines de recuperación, rerankers y generación iterativa.

![Patrones de RAG avanzado](/img/advanced-rag-patterns.png)

## TL;DR
- La **recuperación híbrida (hybrid retrieval)** combina búsqueda vectorial (semántica) con búsqueda por palabras clave (coincidencias exactas) para lograr una precisión entre 15 y 25 % mejor.
- El **reranking** mejora la precisión entre 20 y 40 %, pero añade entre 50 y 200 ms de latencia.
- La **recuperación multi-hop (multi-hop retrieval)** permite razonamiento complejo, pero incrementa los costos entre 2 y 3 veces.
- **GraphRAG** usa grafos de conocimiento para un razonamiento complejo 6× más económico y preciso.
- El **almacenamiento en caché (caching)** reduce entre 60 y 80 % los costos de las consultas repetidas.

## Inicio rápido (hágalo ahora)
1. **Comience con búsqueda híbrida**: combine vectores y palabras clave para lograr mejor cobertura.
2. **Añada reranking**: use modelos cross-encoder como BGE-reranker para obtener precisión.
3. **Considere GraphRAG**: para relaciones complejas y ahorros de costo de 6×.
4. **Implemente caché**: almacene embeddings y respuestas finales en caché para reducir costos.
5. **Pruebe multi-hop**: construya cadenas de consultas para recopilar información compleja.
6. **Mida todo**: supervise precisión, latencia y costos con cada cambio.

## La idea (un poco más a fondo)
Un RAG básico recupera unos pocos documentos y los entrega a un modelo. El RAG avanzado añade pasos adicionales de recuperación, reordena los resultados y usa transformaciones de consulta para encontrar un contexto mejor. Al encadenar recuperación y generación, el sistema puede investigar temas, seguir citas o resumir corpus grandes.

## Diagrama
![Flujo de RAG avanzado](/img/diagrams/advanced-rag-flow.svg)

## Conceptos clave
- **Expansión de consultas (Query Expansion)**: reformula la pregunta con sinónimos o prompts de seguimiento.
- **Búsqueda híbrida (Hybrid Search)**: combina embeddings densos con filtros tradicionales de palabras clave.
- **Reranking**: usa un modelo cross-encoder para puntuar y reordenar los fragmentos recuperados.
- **Recuperación multi-hop (Multi-Hop Retrieval)**: ejecuta búsquedas sucesivas para recorrer documentos relacionados.
- **GraphRAG**: usa grafos de conocimiento con aristas ponderadas mediante PageRank para el razonamiento complejo.
- **Caché (Caching)**: almacena fragmentos útiles o respuestas finales para evitar trabajo repetido.

## Métricas de costo y rendimiento

### Rendimiento de recuperación
| Método | Precisión | Latencia | Costo/consulta | Caso de uso |
|--------|----------|----------|----------------|-------------|
| Búsqueda vectorial | 70-80% | 50-100ms | $0.001-0.005 | Búsqueda semántica general |
| Búsqueda híbrida | 80-90% | 80-150ms | $0.002-0.008 | Precisión/velocidad equilibradas |
| Búsqueda con reranking | 85-95% | 150-300ms | $0.005-0.015 | Se necesita alta precisión |
| Multi-hop | 90-98% | 500-2000ms | $0.010-0.050 | Razonamiento complejo |

### Impacto de la caché
- **Caché de embeddings**: reducción de costos de 60-80 % para consultas repetidas.
- **Caché de respuestas**: reducción de costos de más de 90 % para preguntas idénticas.
- **Caché de fragmentos**: reducción de costos de 40-60 % para el procesamiento de documentos.

## GraphRAG frente a RAG tradicional

GraphRAG amplía el RAG tradicional mediante grafos de conocimiento en lugar de solo similitud vectorial. Al convertir documentos en nodos de un grafo de conocimiento y recorrer aristas ponderadas mediante PageRank durante la consulta, GraphRAG entrega respuestas que son a la vez más económicas (6×) y más fáciles de rastrear que las búsquedas basadas únicamente en vectores.

### Comparación: RAG frente a GraphRAG

| Aspecto | RAG tradicional | GraphRAG |
|--------|-----------------|----------|
| **Mecanismo de recuperación** | Búsqueda de similitud basada en vectores | Recorrido de grafo de conocimiento con PageRank |
| **Comprensión contextual** | Limitada a los fragmentos de documentos recuperados | Mejorada por las relaciones entre entidades y la estructura del grafo |
| **Manejo de consultas complejas** | Tiene dificultades con el razonamiento multi-hop | Destaca en razonamiento multi-hop y relaciones complejas |
| **Explicabilidad** | Transparencia limitada del razonamiento | Alta transparencia mediante rutas de recorrido del grafo |
| **Precisión** | 70-85% en consultas complejas | 85-95% en tareas de razonamiento complejo |
| **Eficiencia de costos** | Mayor uso de tokens para el contexto | 6× más económico gracias a la recuperación dirigida |
| **Complejidad de configuración** | Indexación vectorial sencilla | Requiere construir un grafo de conocimiento |
| **Ideal para** | Búsqueda semántica general y preguntas y respuestas simples | Razonamiento complejo, investigación y aplicaciones intensivas en conocimiento |

### Cuándo elegir GraphRAG

**Use GraphRAG cuando:**
- Sus datos tienen relaciones complejas (por ejemplo, Wikipedia, artículos de investigación o documentos legales).
- Necesita capacidades de razonamiento multi-hop.
- La explicabilidad y la trazabilidad son cruciales.
- Está construyendo aplicaciones intensivas en conocimiento.
- La optimización de costos es importante (6× más económico que el RAG tradicional).

**Use RAG tradicional cuando:**
- Sus datos son principalmente texto no estructurado.
- Necesita una búsqueda semántica rápida y sencilla.
- Las relaciones entre entidades no son críticas.
- Está creando un prototipo o tiene recursos limitados para construir grafos.
- Sus consultas son directas y no requieren razonamiento complejo.

### Implementación de GraphRAG

1. **Construcción del grafo de conocimiento**
   - Extraiga entidades y relaciones de los documentos.
   - Construya la estructura del grafo con nodos (entidades) y aristas (relaciones).
   - Aplique el algoritmo PageRank para ponderar la importancia de las aristas.

2. **Procesamiento de consultas**
   - Analice la consulta para identificar las entidades clave.
   - Recorra el grafo mediante rutas ponderadas por PageRank.
   - Recupere subgrafos relevantes en lugar de fragmentos de documentos.

3. **Generación de respuestas**
   - Use el contexto del grafo recuperado para obtener respuestas más precisas.
   - Proporcione rutas de razonamiento rastreables.
   - Genere explicaciones basadas en el recorrido del grafo.

## Árbol de decisión: ¿qué patrón de RAG usar?

```
Inicio: construcción de un sistema RAG
│
├─ ¿Sus datos tienen relaciones complejas?
│  ├─ SÍ → Use GraphRAG (85-95% de precisión, 6× más económico, razonamiento complejo)
│  └─ NO → Continúe con la siguiente pregunta
│
├─ ¿La precisión es más importante que la velocidad?
│  ├─ SÍ → ¿El presupuesto es flexible?
│  │  ├─ SÍ → Use Multi-hop + Reranking (90-98% de precisión, $0.01-0.05/consulta)
│  │  └─ NO → Use Hybrid + Reranking (85-95% de precisión, $0.005-0.015/consulta)
│  └─ NO → ¿Es un sistema nuevo?
│     ├─ SÍ → Comience con Vector Search (70-80% de precisión, $0.001-0.005/consulta)
│     └─ NO → Use Hybrid Search (80-90% de precisión, $0.002-0.008/consulta)
│
├─ ¿Tiene consultas repetidas?
│  ├─ SÍ → Implemente caché (reducción de costos de 60-90%)
│  └─ NO → Omita la caché inicialmente
│
└─ ¿Necesita actualizaciones en tiempo real?
   ├─ SÍ → Use recuperación en streaming + indexación incremental
   └─ NO → Use procesamiento por lotes + reindexación periódica
```

## Cuándo usarlo
- **Búsqueda vectorial**: búsqueda semántica general, prototipado y requisitos de baja latencia.
- **Búsqueda híbrida**: sistemas de producción que necesitan precisión/velocidad equilibradas.
- **Reranking**: aplicaciones de alta precisión y dominios legales o médicos.
- **Multi-hop**: razonamiento complejo, asistentes de investigación y seguimiento de citas.
- **GraphRAG**: aplicaciones intensivas en conocimiento, relaciones complejas y optimización de costos.
- **Caché**: sistemas con mucho tráfico, consultas repetidas y optimización de costos.

## Lista de verificación de implementación

### Fase 1: base
- [ ] **Preparación de datos**
  - [ ] Estrategia de segmentación de documentos definida (500-1000 caracteres con solapamiento).
  - [ ] Esquema de metadatos diseñado (fuente, fecha, tipo, etc.).
  - [ ] Proceso de control de calidad para limpieza de datos.
- [ ] **Recuperación básica**
  - [ ] Base de datos vectorial seleccionada y configurada.
  - [ ] Modelo de embeddings elegido y probado.
  - [ ] Umbral de similitud ajustado (comience con 0.7).
  - [ ] Métricas básicas de evaluación implementadas.

### Fase 2: mejora
- [ ] **Búsqueda híbrida**
  - [ ] Búsqueda por palabras clave integrada (BM25 o similar).
  - [ ] Algoritmo de fusión implementado (RRF, ponderado).
  - [ ] Rendimiento comparado con la alternativa de solo vectores.
- [ ] **Reranking**
  - [ ] Modelo cross-encoder seleccionado (BGE-reranker, Cohere).
  - [ ] Pipeline de reranking implementado.
  - [ ] Recuperación top-k optimizada (20-50 → 5-10).
  - [ ] Impacto de latencia medido.

### Fase 3: optimización
- [ ] **Estrategia de caché**
  - [ ] Caché de embeddings implementada (Redis/Memcached).
  - [ ] Caché de respuestas para consultas idénticas.
  - [ ] Estrategia de invalidación de caché definida.
  - [ ] Monitoreo de tasa de aciertos de caché.
- [ ] **Multi-hop (si es necesario)**
  - [ ] Lógica de descomposición de consultas.
  - [ ] Almacenamiento de resultados intermedios.
  - [ ] Prompts de chain-of-thought.
  - [ ] Monitoreo de costos para múltiples llamadas a LLM.

### Fase 4: producción
- [ ] **Monitoreo y observabilidad**
  - [ ] Seguimiento de latencia de consultas.
  - [ ] Panel de métricas de precisión.
  - [ ] Monitoreo de costo por consulta.
  - [ ] Manejo de tasa de errores y alternativas de respaldo.
- [ ] **Ajuste de rendimiento**
  - [ ] Pruebas de carga completadas.
  - [ ] Autoescalado configurado.
  - [ ] Circuit breakers implementados.
  - [ ] Framework de pruebas A/B listo.

## Ejemplos
- [ColBERT](https://github.com/stanford-futuredata/ColBERT): reranker eficiente de interacción tardía para búsqueda.
- [LlamaIndex RAG pipeline](https://github.com/run-llama/llama_index): cadenas de recuperación modulares con transformaciones de consulta.
- [OpenAI function calling with retrieval](https://platform.openai.com/docs/guides/function-calling): permite que los modelos decidan búsquedas de seguimiento.
- [Microsoft GraphRAG](https://github.com/microsoft/graphrag): RAG impulsado por grafos de conocimiento con ponderación PageRank; incluye los métodos estándar GraphRAG y FastGraphRAG.

## Dificultades frecuentes
- Ignorar las puntuaciones de relevancia puede conducir a respuestas alucinadas.
- Los fragmentos demasiado pequeños rompen el contexto; los demasiado grandes desperdician tokens.
- Los pipelines complejos incrementan la latencia y la sobrecarga de mantenimiento.

## Profundizaciones y por qué

### Guías de implementación
- **[Pinecone Hybrid Search Guide](https://www.pinecone.io/learn/hybrid-search/)**: búsqueda híbrida lista para producción con ejemplos de código y ajuste de rendimiento.
- **[Weaviate Hybrid Search Tutorial](https://weaviate.io/developers/weaviate/search/hybrid)**: implementación paso a paso con conjuntos de datos reales.

### Herramientas y frameworks
- **[Haystack RAG Pipeline](https://docs.haystack.deepset.ai/docs/pipelines)**: framework RAG de nivel empresarial con evaluación integrada.
- **[LangGraph Multi-Agent RAG](https://langchain-ai.github.io/langgraph/concepts/multi_agent/)**: sistemas multiagente para recopilar información compleja.

### Optimización de costos
- **[Vector Database Cost Comparison](https://zilliz.com/comparison)**: análisis detallado de costos entre distintas bases de datos vectoriales.

## Próximos pasos
- **Explore**: [Almacenes de vectores y embeddings](vector-stores-and-embeddings.md) para mejorar la indexación.
- **Orqueste**: [Frameworks de orquestación](../../ai-architecture-topics/orchestration-frameworks.md) para gestionar la recuperación de varios pasos.
- **Evalúe**: [Evaluación y observabilidad](../../ai-architecture-topics/evaluation-and-observability.md) para medir la calidad.

> **Nota de traducción:** Traducción al español (es-EC) de `ai-architecture-topics/advanced-rag.md` del repositorio fuente, revisada contra el commit `298c732`.
