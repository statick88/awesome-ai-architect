# Análisis de requisitos

> **Nota de traducción**: traducción de `solution-architecture/requirements-analysis.md` del repositorio fuente, commit `298c732ee303f7b215ab34daa07b9bf686b37eed`.

> **📚 Parte de la base de conocimientos [Awesome AI Architect](../../README.md)**: domine el análisis de requisitos y los requisitos arquitectónicamente significativos para la arquitectura de soluciones.

![Análisis de requisitos](/img/sa/requirements-analysis.png)

## En resumen

**El análisis de requisitos (Requirements Analysis) es la base de una arquitectura de soluciones exitosa.** Cierra la brecha entre las necesidades de negocio y la implementación técnica al identificar, documentar y priorizar requisitos funcionales y no funcionales. La clave es distinguir entre requisitos ordinarios y requisitos arquitectónicamente significativos (Architecturally Significant Requirements, ASR) que moldean fundamentalmente el diseño del sistema.

**Idea clave:** no todos los requisitos son iguales; concéntrese en los ASR que impulsan decisiones arquitectónicas y use escenarios de atributos de calidad para que los requisitos sean comprobables y medibles.

## Descripción general

El análisis de requisitos es una disciplina crítica de la arquitectura de soluciones que implica identificar, documentar, analizar y priorizar sistemáticamente los requisitos para asegurar una entrega exitosa de la solución. Sirve como puente entre las necesidades de las partes interesadas del negocio y la implementación técnica, y proporciona una hoja de ruta clara para arquitectos y equipos de desarrollo.

## Tipos de requisitos

### Requisitos funcionales

Los requisitos funcionales definen **qué** debe hacer el sistema: los comportamientos, características y capacidades específicas que este debe proporcionar para cumplir los objetivos de negocio.

**Características:**
- Describen el comportamiento y la funcionalidad del sistema.
- Definen las interacciones de usuario y las respuestas del sistema.
- Especifican reglas y lógica de negocio.
- Detallan el procesamiento y las transformaciones de datos.

**Ejemplo:**
```
The system shall allow users to create, edit, and delete customer profiles.
The system shall validate email addresses using RFC 5322 standards.
The system shall generate monthly sales reports automatically.
```

### Requisitos no funcionales (atributos de calidad)

Los requisitos no funcionales definen **qué tan bien** debe realizar el sistema sus funciones: las características de calidad que determinan el éxito del sistema.

**Categorías clave:**
- **Rendimiento**: tiempos de respuesta, throughput, utilización de recursos.
- **Confiabilidad**: disponibilidad, tolerancia a fallos, recuperabilidad.
- **Seguridad**: autenticación, autorización y protección de datos.
- **Usabilidad**: experiencia de usuario, accesibilidad y facilidad de aprendizaje.
- **Mantenibilidad**: modularidad, capacidad de prueba y modificabilidad.
- **Escalabilidad**: capacidad para manejar una carga creciente.
- **Compatibilidad**: integración con sistemas existentes.

## Requisitos arquitectónicamente significativos (Architecturally Significant Requirements, ASR)

### ¿Qué hace que un requisito sea arquitectónicamente significativo?

Los ASR son requisitos que tienen un impacto significativo en la arquitectura del sistema. Impulsan decisiones de diseño importantes e influyen en la estructura general del sistema.

**Criterios para ASR:**
1. **Alto impacto de negocio**: crítico para el éxito del negocio.
2. **Complejidad técnica**: requiere una consideración arquitectónica significativa.
3. **Preocupaciones transversales**: afecta a varios componentes del sistema.
4. **Enfoque en atributos de calidad**: principalmente requisitos no funcionales.
5. **Prioridad de las partes interesadas**: alta importancia para las partes interesadas clave.

### Identificación de ASR

```mermaid
graph TB
    subgraph "Proceso de identificación de ASR"
        A[Recopilar todos los requisitos]
        B[Analizar el impacto de negocio]
        C[Evaluar la complejidad técnica]
        D[Evaluar los efectos transversales]
        E[Priorizar según el valor para las partes interesadas]
        F[Clasificar como ASR o requisito regular]
    end

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F

    subgraph "Características de los ASR"
        G[Alto valor de negocio]
        H[Impacto arquitectónico]
        I[Enfoque en atributos de calidad]
        J[Efectos entre sistemas]
    end

    F --> G
    F --> H
    F --> I
    F --> J
```

### Plantilla de documentación de ASR

**ID de ASR**: ASR-001
**Título**: requisitos de tiempo de respuesta del sistema
**Descripción**: el sistema debe responder a las solicitudes de usuario en un plazo de 2 segundos para el 95 % de las transacciones.
**Justificación de negocio**: satisfacción del cliente y ventaja competitiva.
**Atributo de calidad**: rendimiento.
**Partes interesadas**: usuarios finales, propietarios de negocio.
**Prioridad**: alta.
**Criterios de aceptación**:
- Tiempo de respuesta ≤ 2 segundos para el 95 % de las solicitudes.
- Medido en condiciones de carga normales.
- Incluye la latencia de red.

## Escenarios de atributos de calidad

### Formato de escenario de atributos de calidad de SEI

Los escenarios de atributos de calidad proporcionan una forma estructurada de especificar requisitos no funcionales mediante un formato consistente.

**Componentes del escenario:**
1. **Fuente**: quién o qué genera el estímulo.
2. **Estímulo**: qué activa el escenario.
3. **Entorno**: condiciones del sistema cuando ocurre el estímulo.
4. **Artefacto**: qué parte del sistema se ve afectada.
5. **Respuesta**: cómo debe responder el sistema.
6. **Medida de respuesta**: cómo medir el éxito.

### Plantilla de escenario

```
When <source> <stimulus> under <environment>,
the <artifact> shall <response> within <response measure>
```

**Ejemplo de escenario de rendimiento:**
```
When a user submits a search request under normal load conditions,
the search system shall return results within 2 seconds
for 95% of requests with 1000 concurrent users.
```

### Escenarios comunes de atributos de calidad

#### Escenarios de rendimiento
- **Tiempo de respuesta**: «el sistema responde a las solicitudes de usuario en X segundos».
- **Throughput**: «el sistema procesa X transacciones por segundo».
- **Utilización de recursos**: «el sistema no utiliza más de X % de la memoria disponible».

#### Escenarios de disponibilidad
- **Tiempo de actividad**: «el sistema está disponible el 99,9 % del tiempo».
- **Tiempo de recuperación**: «el sistema se recupera de un fallo en X minutos».
- **Tolerancia a fallos**: «el sistema continúa funcionando con fallos de X % de los componentes».

#### Escenarios de seguridad
- **Autenticación**: «el sistema verifica la identidad del usuario antes de conceder acceso».
- **Autorización**: «el sistema restringe el acceso según los roles de usuario».
- **Protección de datos**: «el sistema cifra los datos confidenciales en tránsito y en reposo».

## Trazabilidad de requisitos

### Matriz de trazabilidad

La trazabilidad de requisitos asegura que todos los requisitos se aborden durante el ciclo de vida de desarrollo y puedan rastrearse hasta su justificación de negocio.

```mermaid
graph LR
    subgraph "Flujo de trazabilidad"
        A[Objetivos de negocio]
        B[Requisitos de negocio]
        C[Requisitos funcionales]
        D[Requisitos técnicos]
        E[Casos de prueba]
        F[Implementación]
    end

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F

    B -.-> A
    C -.-> B
    D -.-> C
    E -.-> D
    F -.-> E
```

### Beneficios de la trazabilidad
- **Análisis de impacto**: comprenda el efecto de los cambios de requisitos.
- **Análisis de cobertura**: asegure que se implementen todos los requisitos.
- **Cumplimiento**: cumpla los requisitos normativos y de auditoría.
- **Gestión de cambios**: haga seguimiento de la evolución de los requisitos.

## Priorización de requisitos

### Técnicas de priorización

#### Método MoSCoW
- **Debe tener (Must Have)**: crítico para el éxito del sistema.
- **Debería tener (Should Have)**: importante, pero no crítico.
- **Podría tener (Could Have)**: deseable si los recursos lo permiten.
- **No tendrá (Won't Have)**: no se incluye en la versión actual.

#### Modelo Kano
- **Básico**: características esperadas (factores de higiene).
- **Rendimiento**: relación lineal de satisfacción.
- **Entusiasmo**: características inesperadas que deleitan a los usuarios.

#### Matriz valor frente a esfuerzo
```mermaid
quadrantChart
    title Matriz de valor frente a esfuerzo
    x-axis Bajo esfuerzo --> Alto esfuerzo
    y-axis Bajo valor --> Alto valor
    quadrant-1 Alto valor, bajo esfuerzo
    quadrant-2 Alto valor, alto esfuerzo
    quadrant-3 Bajo valor, bajo esfuerzo
    quadrant-4 Bajo valor, alto esfuerzo

    Ganancias rápidas: [0.2, 0.8]
    Proyectos principales: [0.8, 0.8]
    Complementos: [0.2, 0.2]
    Cuestionables: [0.8, 0.2]
```

## Problemas comunes en el análisis de requisitos

### 1. Centrarse solo en los requisitos funcionales
**Problema**: ignorar los requisitos no funcionales lleva a sistemas que funcionan, pero no satisfacen las expectativas de calidad.

**Solución**: use escenarios de atributos de calidad para hacer explícitos y medibles los requisitos no funcionales.

### 2. Requisitos vagos y no medibles
**Problema**: requisitos como «el sistema debe ser rápido» no son accionables.

**Solución**: use criterios específicos y medibles, con criterios de aceptación claros.

### 3. Falta de aportes de las partes interesadas
**Problema**: los requisitos no reflejan las necesidades reales de los usuarios.

**Solución**: involucre a todas las partes interesadas pertinentes durante todo el proceso de requisitos.

### 4. Crecimiento descontrolado de requisitos
**Problema**: agregar continuamente requisitos nuevos sin una evaluación adecuada.

**Solución**: establezca un proceso formal de control de cambios y análisis de impacto.

### 5. Trazabilidad deficiente
**Problema**: no se pueden rastrear los requisitos durante la implementación.

**Solución**: mantenga una matriz de trazabilidad y utilice herramientas de gestión de requisitos.

## Proceso de análisis de requisitos

### 1. Obtención de requisitos
- **Entrevistas a partes interesadas**: conversaciones directas con partes interesadas clave.
- **Talleres**: sesiones colaborativas con varias partes interesadas.
- **Observación**: observar a los usuarios realizar sus tareas.
- **Análisis de documentos**: revisar documentación y sistemas existentes.
- **Creación de prototipos**: crear maquetas para validar requisitos.

### 2. Documentación de requisitos
- **Casos de uso**: describen las interacciones de usuario.
- **Historias de usuario**: formato ágil para requisitos.
- **Especificaciones de requisitos**: requisitos escritos detallados.
- **Escenarios de atributos de calidad**: requisitos no funcionales estructurados.

### 3. Análisis de requisitos
- **Análisis de factibilidad**: ¿puede implementarse el requisito?
- **Análisis de impacto**: ¿cuáles son las consecuencias de este requisito?
- **Resolución de conflictos**: ¿cómo manejar requisitos conflictivos?
- **Priorización**: ¿qué requisitos son los más importantes?

### 4. Validación de requisitos
- **Revisión de las partes interesadas**: confirmar requisitos con las partes interesadas.
- **Creación de prototipos**: construir prototipos para validar la comprensión.
- **Pruebas**: crear casos de prueba para verificar requisitos.
- **Trazabilidad**: asegurar que los requisitos puedan rastrearse hasta los objetivos de negocio.

## Herramientas y técnicas

### Herramientas de gestión de requisitos
- **Jira**: seguimiento de incidencias y gestión de requisitos.
- **Confluence**: documentación colaborativa.
- **Azure DevOps**: requisitos y desarrollo integrados.
- **IBM DOORS**: gestión de requisitos empresarial.
- **ReqSuite**: gestión de requisitos especializada.

### Técnicas de modelado
- **Diagramas de casos de uso**: muestran las interacciones del sistema.
- **Diagramas de actividad**: modelan procesos de negocio.
- **Diagramas de secuencia**: muestran flujos de interacción.
- **Diagramas de estados**: modelan el comportamiento del sistema.

### Técnicas de análisis
- **Análisis FODA (SWOT Analysis)**: fortalezas, oportunidades, debilidades y amenazas.
- **Análisis de causa raíz**: identifica problemas subyacentes.
- **Análisis de brechas**: compara el estado actual con el deseado.
- **Análisis de riesgos**: identifica y evalúa riesgos.

## Buenas prácticas

### 1. Comience con los objetivos de negocio
Inicie siempre el análisis de requisitos comprendiendo los objetivos de negocio y los criterios de éxito.

### 2. Involucre a todas las partes interesadas
Incluya representantes de todos los grupos de partes interesadas durante todo el proceso.

### 3. Use múltiples técnicas de obtención
Combine entrevistas, talleres, observación y análisis de documentos para obtener requisitos integrales.

### 4. Haga comprobables los requisitos
Redacte los requisitos de modo que permitan pruebas y validación claras.

### 5. Mantenga la trazabilidad
Conserve enlaces claros entre los objetivos de negocio, los requisitos y la implementación.

### 6. Gestione los cambios sistemáticamente
Establezca procesos formales para los cambios de requisitos y el análisis de impacto.

### 7. Céntrese en los ASR
Priorice los requisitos arquitectónicamente significativos que impulsan las decisiones de diseño.

### 8. Use escenarios de atributos de calidad
Estructure los requisitos no funcionales con el formato de escenario de SEI.

## Conclusión

El análisis de requisitos es la piedra angular de una arquitectura de soluciones exitosa. Al identificar, documentar y priorizar sistemáticamente los requisitos funcionales y no funcionales, los arquitectos pueden asegurar que las soluciones satisfagan las necesidades de negocio mientras mantienen los atributos de calidad necesarios. La clave es distinguir entre requisitos ordinarios y ASR, utilizar escenarios de atributos de calidad para que los requisitos sean medibles y mantener la trazabilidad durante todo el ciclo de vida del desarrollo.

Recuerde: una gran arquitectura empieza con un gran análisis de requisitos. Invierta el tiempo necesario desde el inicio para definir bien los requisitos, y el resto del proceso de desarrollo será mucho más fluido y exitoso.

---

## Referencias

- Software Engineering Institute (SEI): escenarios de atributos de calidad.
- IEEE 830: especificaciones de requisitos de software.
- ISO/IEC 25010: modelo de calidad de software.
- BABOK Guide: cuerpo de conocimientos de análisis de negocio.
- «Software Requirements», de Karl Wiegers.
- «Requirements Engineering», de Elizabeth Hull, Ken Jackson y Jeremy Dick.
