# Laboratorio · RAG local con corpus versionado, citas y abstención

> **Material pedagógico propio.** Profundización de M05 para el sprint ABP 2: conocimiento y RAG. No es una traducción ni una implementación productiva.
>
> **Cobertura S20–S21:** datos e IA del ciclo SDLC agéntico; RA3 (implementar y evaluar RAG/agentes controlados); ABP/Elaboración de Proyectos como evidencia del sprint 2; preparación invertida, práctica guiada, revisión en pares y reflexión. Aplica el marco curricular, el proyecto integrador y la matriz de evaluación del curso.

## Objetivo

Construir y evaluar una recuperación léxica local sobre un corpus **sintético y versionado**. Al terminar, podrás mostrar qué fragmento respalda cada resultado mediante una cita reproducible y abstenerte cuando no exista evidencia. El laboratorio enseña recuperación, no generación: una coincidencia léxica no prueba que una respuesta sea verdadera.

## Prerrequisitos

- Haber estudiado M05 o poder explicar corpus autorizado, procedencia, cita y abstención.
- Python 3 disponible en tu equipo. Se usa sólo la biblioteca estándar (`argparse`, `json`, `pathlib`, `re` y `collections`).
- Una terminal y un directorio local vacío. No necesitas cuenta, red, API, modelo, base vectorial ni credenciales.
- Usar únicamente los datos ficticios de este documento; no añadas datos personales, institucionales o confidenciales.

## Producto y límites

Crearás `rag-local/` con un manifiesto de corpus, tres documentos ficticios, un recuperador, consultas y evaluación. La versión del corpus queda en `corpus/manifest.json`; las citas tienen la forma `[ID@VERSIÓN]`. Si no hay términos recuperables, el programa devuelve `sin_evidencia` y no propone una fuente.

La puntuación es el número de términos de la consulta que aparecen en un documento. Es una línea base deliberadamente simple: no comprende sinónimos, negaciones, contexto ni consultas compuestas. No la uses para tomar decisiones reales.

## Procedimiento

### 1. Preparación invertida: declara la procedencia

Crea un directorio de trabajo y el manifiesto. La versión `2025.1` identifica el conjunto exacto que vas a evaluar; cambiar cualquier documento exige incrementar la versión y repetir la evaluación.

```sh
mkdir -p rag-local/corpus
cd rag-local

cat > corpus/manifest.json <<'EOF'
{
  "corpus_id": "biblioteca-ficticia",
  "version": "2025.1",
  "license": "datos sinteticos para aprendizaje",
  "documents": [
    {"id": "prestamos", "file": "prestamos.txt", "version": "1.0"},
    {"id": "horarios", "file": "horarios.txt", "version": "1.0"},
    {"id": "privacidad", "file": "privacidad.txt", "version": "1.0"}
  ]
}
EOF

cat > corpus/prestamos.txt <<'EOF'
La biblioteca ficticia presta libros durante catorce dias. Se permite una renovacion si no existe una reserva.
EOF
cat > corpus/horarios.txt <<'EOF'
La biblioteca ficticia atiende de lunes a viernes desde las 08:00 hasta las 18:00.
EOF
cat > corpus/privacidad.txt <<'EOF'
El asistente ficticio no solicita ni conserva datos personales de estudiantes.
EOF
```

Registra en `politica-procedencia.md` que estas tres fuentes locales, en la versión indicada, son las únicas autorizadas. Declara también esta regla: «si no hay evidencia recuperada, el sistema responde `sin_evidencia`; no completa ni inventa una respuesta».

### 2. Define consultas y expectativas antes de recuperar

Crea el conjunto de evaluación. La expectativa se escribe antes de ejecutar el programa para no ajustar el criterio al resultado. `source_id: null` representa una abstención esperada.

```sh
cat > preguntas.json <<'EOF'
[
  {"id": "P01", "question": "prestamo libros catorce dias", "expected_state": "con_evidencia", "expected_source_id": "prestamos"},
  {"id": "P02", "question": "renovacion reserva", "expected_state": "con_evidencia", "expected_source_id": "prestamos"},
  {"id": "P03", "question": "atiende lunes viernes", "expected_state": "con_evidencia", "expected_source_id": "horarios"},
  {"id": "P04", "question": "conserva datos personales", "expected_state": "con_evidencia", "expected_source_id": "privacidad"},
  {"id": "P05", "question": "multa por retraso", "expected_state": "sin_evidencia", "expected_source_id": null}
]
EOF
```

### 3. Construye el recuperador léxico y el contrato de citas

Guarda el siguiente programa como `recuperar.py`. Sólo usa Python estándar, ordena empates por `id` y devuelve la fuente, la versión, un pasaje y una cita cuando existe al menos una coincidencia. No redacta una respuesta sobre el mundo.

```sh
cat > recuperar.py <<'PY'
import argparse
import json
import re
from collections import Counter
from pathlib import Path

TOKEN = re.compile(r"[a-záéíóúñü0-9]+", re.IGNORECASE)


def tokens(text):
    return TOKEN.findall(text.lower())


def load_corpus(root):
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    documents = []
    for item in manifest["documents"]:
        text = (root / item["file"]).read_text(encoding="utf-8").strip()
        documents.append({**item, "text": text, "terms": Counter(tokens(text))})
    return manifest, documents


def retrieve(question, manifest, documents):
    query_terms = Counter(tokens(question))
    ranked = []
    for document in documents:
        score = sum(min(count, document["terms"][term]) for term, count in query_terms.items())
        ranked.append((score, document))
    score, document = sorted(ranked, key=lambda pair: (-pair[0], pair[1]["id"]))[0]
    if score == 0:
        return {
            "state": "sin_evidencia", "source": None, "passage": None,
            "citation": None, "score": 0
        }
    source = {"id": document["id"], "version": document["version"], "corpus_version": manifest["version"]}
    return {
        "state": "con_evidencia", "source": source, "passage": document["text"],
        "citation": f"[{document['id']}@{document['version']}; corpus@{manifest['version']}]",
        "score": score
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--question", required=True)
    args = parser.parse_args()
    manifest, documents = load_corpus(Path("corpus"))
    print(json.dumps({"question": args.question, **retrieve(args.question, manifest, documents)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
PY
```

### 4. Ejecuta, conserva resultados y evalúa recuperación y abstención

Ejecuta todas las consultas con el siguiente verificador. Genera `resultados.jsonl`, compara el estado y la fuente con las expectativas, calcula métricas y falla si se atribuye una fuente a un caso de abstención. Así se distingue una recuperación incorrecta de una respuesta sin soporte.

```sh
python3 - <<'PY'
import json
import subprocess
from pathlib import Path

cases = json.loads(Path("preguntas.json").read_text(encoding="utf-8"))
results, correct_sources, abstention_cases, correct_abstentions = [], 0, 0, 0
for case in cases:
    raw = subprocess.check_output(
        ["python3", "recuperar.py", "--question", case["question"]], text=True
    )
    result = json.loads(raw)
    result["id"] = case["id"]
    results.append(result)
    actual_source = None if result["source"] is None else result["source"]["id"]
    if actual_source == case["expected_source_id"] and result["state"] == case["expected_state"]:
        correct_sources += 1
    if case["expected_state"] == "sin_evidencia":
        abstention_cases += 1
        if result["state"] == "sin_evidencia" and actual_source is None:
            correct_abstentions += 1

Path("resultados.jsonl").write_text(
    "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in results), encoding="utf-8"
)
total = len(cases)
print(f"atribucion_correcta={correct_sources}/{total} ({correct_sources / total:.0%})")
print(f"abstencion_correcta={correct_abstentions}/{abstention_cases} ({correct_abstentions / abstention_cases:.0%})")
if correct_abstentions != abstention_cases:
    raise SystemExit("FALLO: se atribuyó una fuente a una consulta que debía abstenerse.")
if correct_sources != total:
    raise SystemExit("REVISAR: la línea base no alcanzó todas las expectativas; conserva el resultado y explica el fallo.")
print("Evaluación aprobada: fuentes y abstención coinciden con el conjunto versionado.")
PY
```

El resultado esperado con el corpus sin cambios es `atribucion_correcta=5/5 (100%)`, `abstencion_correcta=1/1 (100%)` y el mensaje de aprobación. Abre `resultados.jsonl`: P01–P04 deben incluir `citation` y P05 debe contener `state: "sin_evidencia"`, `source: null`, `passage: null` y `citation: null`.

### 5. Analiza un límite y realiza revisión en pares

1. Añade a `reporte.md` las dos fórmulas, sus numeradores y denominadores, la versión `2025.1` y una limitación observada. Por ejemplo, «horario nocturno» se abstendría aunque el corpus tenga horarios porque el recuperador no conoce el sinónimo ni infiere intención.
2. Añade una decisión: conservar recuperación léxica como línea base o justificar qué prueba adicional exigirías antes de cambiarla. No introduzcas servicios externos para resolver la limitación.
3. Una pareja reproduce el bloque de evaluación en una copia local, compara `resultados.jsonl` con `preguntas.json` y deja en `revision.md`: fecha, versión de Python, versión del corpus, resultado observado y si verificó P05 como abstención. No incluyas datos personales en ese registro.

## Evidencia esperada

- `corpus/manifest.json` y los tres documentos sintéticos, con identificadores y versiones.
- `politica-procedencia.md`, `preguntas.json`, `recuperar.py` y `resultados.jsonl` reproducibles sin credenciales.
- Salida del verificador, `reporte.md` con métricas y límite conocido, y `revision.md` de la reproducción en pares.
- Citas `[ID@VERSIÓN; corpus@VERSIÓN]` para resultados con evidencia y campos nulos para la abstención P05.

## Criterios de aceptación

- [ ] El corpus es sintético, local y tiene un manifiesto con versión de corpus y versión por documento.
- [ ] El recuperador usa solamente Python estándar y el mismo conjunto produce el mismo orden de resultados; los empates se resuelven por `id`.
- [ ] Cada resultado `con_evidencia` presenta fuente, versión, pasaje, puntuación y cita.
- [ ] P05 se conserva como `sin_evidencia`, sin fuente, pasaje ni cita inventados.
- [ ] `preguntas.json` contiene expectativas previas y el verificador informa atribución y abstención con numerador, denominador y porcentaje.
- [ ] El reporte identifica al menos un límite de la recuperación léxica y no lo disfraza como capacidad semántica.
- [ ] La reproducción en pares registra versión de Python, versión del corpus y resultado, sin datos personales.

## Reflexión

1. ¿Qué cambiaría en tu evidencia si `prestamos.txt` pasara de `1.0` a `1.1`? ¿Por qué no basta reutilizar las métricas anteriores?
2. ¿Por qué una cita permite auditar la recuperación pero no garantiza por sí sola que una respuesta generada sea correcta?
3. ¿En qué caso preferirías abstenerte aunque haya una coincidencia léxica? Relaciónalo con procedencia, vigencia o audiencia.
4. ¿Qué prueba negativa añadirías antes de reemplazar esta línea base por recuperación semántica?

## Rúbrica (20 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Procedencia y corpus versionado | 4 | Manifiesto, documentos sintéticos y política de fuentes autorizadas |
| Recuperación reproducible y citas | 5 | `recuperar.py`, desempate determinista y cita completa por resultado sustentado |
| Evaluación de recuperación y abstención | 5 | Expectativas previas, `resultados.jsonl`, fórmulas y P05 sin fuente inventada |
| Análisis crítico y decisión | 3 | Límite léxico identificado y siguiente prueba justificada |
| Revisión y evidencia profesional | 3 | Reproducción en pares, versiones registradas y declaración de verificación humana |

**Aprobación:** mínimo 14/20, con los cinco criterios de aceptación técnicos y cero atribuciones inventadas para P05. Una entrega que oculte un fallo de recuperación o declare evidencia inexistente no aprueba hasta corregirse.

## Referencias verificables

- [Unidad M05: RAG y gestión del conocimiento](README.md).
- [Advanced RAG](../../../ai-architecture-topics/advanced-rag.md) y [Vector Stores & Embeddings](../../../ai-architecture-topics/vector-stores-and-embeddings.md) — fuentes de alcance del módulo.
- [W3C PROV](https://www.w3.org/TR/prov-overview/) — conceptos de procedencia.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) — gestión de riesgos y gobernanza de IA.
