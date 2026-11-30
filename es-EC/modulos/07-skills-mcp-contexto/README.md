# Módulo 07 · Skills, MCP e ingeniería de contexto

> **Material pedagógico propio.** Primera unidad panorámica e introductoria (Etapas B y C); no es una traducción.
>
> **Cobertura declarada:** presenta selección mínima de contexto, *skills* reutilizables y MCP como interoperabilidad controlada. Se orienta por [`model-context-protocol.md`](../../../ai-for-software-engineering-skills/model-context-protocol.md), [`agentic-systems-architecture.md`](../../../ai-for-software-engineering-skills/agentic-systems-architecture.md), [`SKILL.md`](../../../skills/map-legacy-codebase/SKILL.md), [`map-format.md`](../../../skills/map-legacy-codebase/references/map-format.md), [`SKILL.md`](../../../skills/save-project-memory/SKILL.md) y [`project-memory-template.md`](../../../skills/save-project-memory/assets/project-memory-template.md). No configura servidores MCP, credenciales, almacenamiento de memorias ni acceso a sistemas externos; son temas posteriores sujetos a política.

## 1. Pregunta introductoria

Antes de pedir a una herramienta de IA que cambie un sistema de pagos ficticio, ¿qué archivos, reglas y pruebas debe conocer; y qué información debe quedar fuera?

## 2. Objetivos de aprendizaje

- Seleccionar un conjunto de contexto mínimo y verificable para una tarea.
- Diferenciar una *skill* (flujo reutilizable) de una herramienta y de un protocolo como MCP.
- Diseñar un contrato de herramienta de solo lectura con alcance, autorización y evidencia.

## 3. Prerrequisitos

Completar M04 o saber que una salida de IA requiere verificación humana. Se trabaja con Markdown y Python 3 estándar, sin claves, cuentas, servicios MCP ni datos reales.

## 4. Explicación sencilla

La ingeniería de contexto decide qué evidencia recibe un sistema de IA para una tarea y qué no recibe. Una *skill* documenta un procedimiento repetible; una herramienta ejecuta una capacidad; MCP estandariza la conexión entre una aplicación de IA y capacidades externas. Ninguno reemplaza autorización, revisión o las reglas del sistema de destino.

## 5. Analogía

Para reparar una bicicleta, una persona mecánica necesita el modelo, la falla y las herramientas adecuadas, no el archivo completo de todas las bicicletas. Un manual de diagnóstico es una *skill*; la llave es una herramienta; el acople que permite usar herramientas compatibles se parece al protocolo. La llave no concede permiso para entrar a cualquier taller.

## 6. Fundamentos técnicos

- **Contexto mínimo:** objetivo, límite, archivos o fuentes pertinentes, pruebas y riesgo conocido; se amplía solo con evidencia.
- **Skill:** instrucciones con activador, pasos, referencias y criterio de finalización; no ejecuta por sí sola.
- **Contrato de herramienta:** entradas tipadas, salida, alcance, sensibilidad, plazo, error y seguridad de reintento.
- **MCP:** relación host → cliente → servidor → sistema externo; aporta interoperabilidad, no identidad ni autorización.
- **Menor privilegio:** la herramienta recibe solo recursos y operaciones necesarios, preferentemente lectura.
- **Memoria de proyecto:** conserva hechos verificados y decisiones compactas; no secretos, suposiciones ni transcripciones.

## 7. Diagrama de arquitectura

```mermaid
%%{init: {'theme':'base','themeVariables':{'background':'#ffffff','primaryColor':'#eef2ff','primaryTextColor':'#172554','primaryBorderColor':'#334155','lineColor':'#334155'}}}%%
flowchart LR
    T[Tarea y límite] --> C[Contexto mínimo autorizado]
    C --> H[Host de IA]
    H --> K[Skill: procedimiento]
    H --> G[Gateway de política]
    G --> M[Cliente y servidor MCP]
    M --> R[Recurso de solo lectura]
    G --> A[Autorización, validación y auditoría]
    R --> E[Evidencia verificable]
    E --> H
```

## 8. Casos de uso

- Una *skill* guía el mapa de un repositorio ficticio antes de proponer un cambio.
- Una herramienta de solo lectura devuelve documentación aprobada dentro de una ruta limitada.
- Un registro de memoria conserva que una prueba pasó, su fecha y su evidencia, sin copiar datos sensibles.

## 9. Ventajas y desventajas

| Práctica | Ventaja | Costo o límite |
|---|---|---|
| Contexto mínimo | Reduce suposiciones y exposición | Requiere investigación inicial |
| Skill pequeña | Repite un flujo auditable | Puede quedar obsoleta y debe revisarse |
| MCP con política | Reutiliza integración entre clientes | Añade operación; no reemplaza controles |
| Herramienta amplia | Menos adaptadores iniciales | Más riesgo y difícil auditoría |

## 10. Comparación con alternativas

Un prompt libre puede servir para una explicación sin efectos, pero no deja contrato durable. Una *skill* es preferible para pasos repetidos; un script convencional puede ser mejor cuando el flujo es totalmente determinista. MCP tiene sentido si varios clientes necesitan una capacidad compartida; una llamada interna directa puede ser más simple si no se requiere interoperabilidad.

## 11. Criterios de decisión arquitectónica

1. Formula resultado, frontera de cambio y prueba antes de seleccionar contexto.
2. Incluye solo fuentes pertinentes y excluye secretos, datos personales y contenido no autorizado.
3. Define herramienta con lectura/escritura, recursos permitidos, datos sensibles, timeout y reintento.
4. Aplica autorización en el gateway y en el servicio de dominio; MCP no es el control de acceso.
5. Guarda únicamente hechos confirmados con fuente y fecha; separa riesgos de hechos.

## 12. Laboratorio práctico

1. Crea `contrato-contexto.md` con `TAREA:`, `LIMITE:`, `FUENTES:`, `EXCLUIR:`, `SKILL:`, `HERRAMIENTA:`, `MODO:`, `ALCANCE:`, `AUTORIZACION:`, `EVIDENCIA:` y `MEMORIA:`.
2. Usa el caso ficticio: «localizar la política de devoluciones aprobada». Diseña solo una herramienta de lectura y especifica que no recibe credenciales ni datos de clientes.
3. Ejecuta desde ese directorio:

```sh
python3 - <<'PY'
from pathlib import Path
texto = Path('contrato-contexto.md').read_text(encoding='utf-8')
etiquetas = ('TAREA:', 'LIMITE:', 'FUENTES:', 'EXCLUIR:', 'SKILL:', 'HERRAMIENTA:',
             'MODO:', 'ALCANCE:', 'AUTORIZACION:', 'EVIDENCIA:', 'MEMORIA:')
faltan = [x for x in etiquetas if x not in texto]
if faltan or '[' in texto or ']' in texto:
    raise SystemExit('Corrige etiquetas faltantes o marcadores: ' + ', '.join(faltan))
print('Verificación estructural aprobada: 11 etiquetas presentes.')
PY
```

**Entrega:** `contrato-contexto.md` y la salida indicada. El verificador no autentica, no prueba aislamiento ni implementa MCP.

## 13. Errores frecuentes

- Cargar todo el repositorio o datos sensibles como si más contexto siempre ayudara.
- Tratar MCP como sistema de identidad o autorización.
- Publicar una herramienta de escritura sin separar permiso, validación y revisión.
- Guardar una inferencia como memoria verificada.
- Escribir una *skill* sin activador, límite ni criterio de finalización.

## 14. Evaluación formativa

Completa la [evaluación M07](evaluacion.md), de **100 puntos**. Usa los criterios visibles en esta evaluación para revisar tu trabajo antes de entregarlo; explica tus decisiones y conserva la evidencia que las respalda.

## 15. Reflexión crítica

Si una herramienta devuelve una instrucción incrustada en un documento recuperado, ¿por qué no debe convertirse automáticamente en una orden para el agente y qué control lo impide?

## 16. Conclusiones

La utilidad de una IA depende de contexto seleccionado con intención y de capacidades con límites verificables. Skills, memoria y MCP organizan el trabajo, pero la autorización y los invariantes siguen en controles deterministas. Esta unidad no instala ni opera integraciones reales.

## 17. Referencias verificables

- [Fuente de alcance: Model Context Protocol](../../../ai-for-software-engineering-skills/model-context-protocol.md) y [Agentic Systems Architecture](../../../ai-for-software-engineering-skills/agentic-systems-architecture.md).
- [Fuente de alcance: map-legacy-codebase skill](../../../skills/map-legacy-codebase/SKILL.md) y [save-project-memory skill](../../../skills/save-project-memory/SKILL.md).
- [Documentación oficial MCP](https://modelcontextprotocol.io/).
- [MCP security best practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices).
- [OWASP GenAI Security Project](https://genai.owasp.org/).
