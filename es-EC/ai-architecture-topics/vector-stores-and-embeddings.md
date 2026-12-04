---
title: "Almacenes de vectores y embeddings"
summary: "Aprenda a almacenar, buscar y recuperar conocimiento de IA mediante bases de datos vectoriales y embeddings"
---

# Almacenes de vectores y embeddings

> Cree sistemas de IA que puedan encontrar y usar información relevante rápidamente mediante búsquedas inteligentes.

![Almacenes de vectores y embeddings](/img/vector-stores-and-embeddings.png)

## TL;DR
- Los **embeddings** son como asignar a cada fragmento de texto un código numérico especial que representa su significado.
- Los **almacenes de vectores (vector stores)** son bases de datos inteligentes que encuentran elementos similares al comparar estos códigos numéricos.
- La **búsqueda por similitud (similarity search)** funciona como encontrar amistades a quienes les gustan las mismas cosas: mientras más cercanos estén los números, más similar será el significado.
- La **segmentación (chunking)** divide documentos grandes en piezas más pequeñas para que la IA encuentre exactamente lo que necesita.

## Inicio rápido (hágalo ahora)
1. **Elija un modelo de embeddings**: comience con `text-embedding-ada-002` de OpenAI o `sentence-transformers` de Hugging Face.
2. **Segmente sus documentos**: divida el texto en piezas de 500-1000 caracteres con algo de solapamiento.
3. **Añada metadatos**: etiquete cada fragmento con la fuente, la fecha y otra información útil.
4. **Indexe en un almacén de vectores**: use Pinecone, Weaviate o Chroma para una configuración sencilla.
5. **Pruebe su búsqueda**: intente encontrar contenido similar y mida qué tan bien funciona.

## La idea (un poco más a fondo)
Los **embeddings** convierten texto en números (vectores) que capturan el significado. Piense en ellos como coordenadas de un mapa: los textos sobre temas similares terminan cerca entre sí, mientras que los temas diferentes quedan lejos.

Los **almacenes de vectores** son bases de datos diseñadas para guardar estos códigos numéricos y encontrar rápidamente los similares. Usan matemáticas (similitud del coseno) para medir qué tan cercanos son, en significado, dos fragmentos de texto.

La **segmentación** divide documentos grandes en piezas más pequeñas porque los modelos de IA funcionan mejor con información enfocada. Es como cortar una pizza grande en porciones: resulta más fácil de manejar y más preciso.

Los **metadatos (metadata)** añaden contexto a cada fragmento: de dónde proviene, cuándo se creó y qué tipo de contenido es. Esto ayuda a filtrar y organizar los resultados de búsqueda.

## Diagrama
![Diagrama de almacenes de vectores y embeddings](/img/diagrams/vector-stores-and-embeddings.png)

## Conceptos clave
- **Modelo de embeddings (Embedding Model)**: IA que convierte texto en números (vectores) que representan significado.
- **Base de datos vectorial (Vector Database)**: base de datos especial optimizada para almacenar y buscar códigos numéricos.
- **Similitud del coseno (Cosine Similarity)**: fórmula matemática que mide qué tan similares son dos fragmentos de texto.
- **Estrategia de segmentación (Chunking Strategy)**: cómo dividir documentos para una comprensión óptima de la IA.
- **Filtrado de metadatos (Metadata Filtering)**: uso de etiquetas para acotar los resultados de búsqueda.

## Cuándo usar esto
- **Úselo cuando**: necesite que la IA encuentre información relevante en colecciones grandes de documentos.
- **Úselo cuando**: construya sistemas RAG que requieran recuperación precisa de conocimiento.
- **Úselo cuando**: quiera buscar por significado y no solo por palabras clave.
- **No lo use cuando**: solo necesite una búsqueda sencilla por palabras clave o tenga conjuntos de datos muy pequeños.
- **Considere alternativas**: motores de búsqueda tradicionales para coincidencias básicas de texto.

## Ejemplos del mundo real
- **Pinecone**: base de datos vectorial que empresas como Shopify usan para la búsqueda de productos → [Pinecone](https://www.pinecone.io/) (búsqueda vectorial de nivel empresarial con escalado automático).
- **Weaviate**: base de datos vectorial de código abierto con modelos de ML integrados → [Weaviate](https://weaviate.io/) (combina búsqueda vectorial con funcionalidades de bases de datos tradicionales).
- **Chroma**: almacén de vectores ligero, perfecto para crear prototipos → [Chroma](https://www.trychroma.com/) (fácil de configurar y usar durante el desarrollo).
- **OpenAI Embeddings**: embeddings de texto estándar de la industria, usados por miles de aplicaciones → [OpenAI Embeddings](https://platform.openai.com/docs/guides/embeddings) (embeddings de alta calidad con una API sencilla).

## Dificultades frecuentes
- **Fragmentos demasiado grandes**: mantenga los fragmentos por debajo de 1000 caracteres para una mejor comprensión de la IA.
- **Sin metadatos**: añada etiquetas de fuente, fecha y tipo para que los resultados de búsqueda sean útiles.
- **Estrategia de segmentación deficiente**: use límites semánticos (párrafos, secciones), no solo conteos de caracteres.
- **Ignorar las puntuaciones de similitud**: use umbrales de similitud para filtrar coincidencias deficientes.

## Profundizaciones y «por qué es genial»
- **[Pinecone Documentation](https://docs.pinecone.io/)**: base de datos vectorial lista para producción con escalado automático y funcionalidades empresariales.
- **[Weaviate Vector Search Guide](https://weaviate.io/developers/weaviate/current/vector-db/vector-search.html)**: guía completa para crear aplicaciones de búsqueda vectorial.
- **[Chroma Quickstart](https://docs.trychroma.com/getting-started)**: la forma más rápida de comenzar con búsqueda vectorial para crear prototipos.
- **[OpenAI Embeddings Best Practices](https://platform.openai.com/docs/guides/embeddings/use-cases)**: guía oficial para usar embeddings eficazmente en producción.
- **[Hugging Face Sentence Transformers](https://www.sbert.net/)**: alternativa de código abierto a los embeddings de OpenAI con muchos modelos preentrenados.
- **[Vector Database Comparison](https://zilliz.com/comparison)**: comparación detallada de distintas bases de datos vectoriales y cuándo usar cada una.

## Próximos pasos
- **Aprenda más**: [Serving y escalado](../../ai-architecture-topics/serving-and-scaling.md): cómo desplegar su sistema de búsqueda vectorial en producción.
- **Pruébelo**: [Pinecone Quickstart](https://docs.pinecone.io/docs/quickstart): cree su primera aplicación de búsqueda vectorial en minutos.
- **Conéctese**: [Vector Search Community](https://github.com/topics/vector-database): únase a conversaciones sobre bases de datos vectoriales y embeddings.

> **Nota de traducción:** Traducción al español (es-EC) de `ai-architecture-topics/vector-stores-and-embeddings.md` del repositorio fuente, revisada contra el commit `298c732`.
