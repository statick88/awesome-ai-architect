# Ejercicio M08 · Ciclo SDD agéntico de punta a punta

> **Material pedagógico propio.**
>
> **Alineación:** M08, proyecto integrador: sprint 4 (calidad y entrega); RA4.
>
> **Metodología:** ABP / Elaboración de Proyectos como evidencia incremental, con preparación invertida, práctica guiada, revisión crítica y decisión humana.
>
> **Seguridad:** kata local y ficticio; Python estándar y Git local; sin red, cuentas, credenciales, paquetes, repositorios remotos ni sistemas reales.

## Objetivo

Completar un cambio pequeño con el ciclo completo de *Specification-Driven Development* (SDD): convertir una necesidad en especificación, investigar el comportamiento existente, elaborar un plan, limitar el *diff*, construir una prueba que falle, implementar el cambio, ejecutar controles automáticos, registrar una crítica de revisión asistida por IA y tomar una decisión humana explícita.

El kata representa reservas ficticias de biblioteca. La regla nueva es: una misma persona no puede tener dos reservas del mismo libro en la misma franja. No se modifica una reserva existente ni se bloquean reservas de otras personas.

## Prerrequisitos

- Haber leído la [unidad M08](README.md) y comprender objetivo, no objetivo, criterio de aceptación y radio de cambio.
- Python 3 estándar disponible: `python3 --version`.
- Git disponible localmente: `git --version`.
- Editor de texto y terminal local.

No se requiere cuenta, token, extensión, modelo, servicio de IA ni conexión de red. La crítica de IA de este ejercicio es un *fixture* pedagógico fijo para que el flujo sea reproducible; no debe presentarse como una revisión real de un proveedor.

## Procedimiento

### 1. Prepare el kata local y su línea base

Trabaje fuera de un repositorio de trabajo y únicamente con estos datos ficticios:

```sh
mkdir -p ~/kata-sdd-reservas
cd ~/kata-sdd-reservas
git init
git config user.name "Estudiante Kata"
git config user.email "estudiante@kata.local"
```

Cree `reservas.py`:

```python
def reservar(reservas, persona, libro, franja):
    """Registra una reserva ficticia y devuelve una copia del listado."""
    nueva_reserva = (persona, libro, franja)
    return {"estado": "aceptada", "reservas": reservas + [nueva_reserva]}
```

Cree `test_reservas.py`:

```python
import unittest

from reservas import reservar


class ReservasTest(unittest.TestCase):
    def test_acepta_primera_reserva(self):
        resultado = reservar([], "Ana", "Clean Code", "lunes-10")
        self.assertEqual("aceptada", resultado["estado"])
        self.assertEqual(
            [("Ana", "Clean Code", "lunes-10")], resultado["reservas"]
        )


if __name__ == "__main__":
    unittest.main()
```

Ejecute la línea base y consérvela:

```sh
python3 -m unittest -v | tee evidencia-linea-base.txt
git add reservas.py test_reservas.py
git commit -m "kata: linea base de reservas"
```

La prueba debe pasar. `evidencia-linea-base.txt` no se incluye en el cambio de producto: es evidencia local de que el kata empezó conocido y estable.

### 2. Escriba la especificación antes de editar

Cree `especificacion.md` con las etiquetas siguientes. Escriba respuestas concretas, no marcadores como `[pendiente]`.

```text
OBJETIVO:
ACTOR_Y_CONTEXTO:
CRITERIO_ACEPTACION_1:
CRITERIO_ACEPTACION_2:
CASO_BORDE:
NO_OBJETIVO:
CONTRATO_DE_SALIDA:
RADIO_AUTORIZADO:
ARCHIVOS_PROHIBIDOS:
RIESGO:
PRUEBA_DE_ACEPTACION:
```

La especificación debe exigir que la segunda reserva idéntica devuelva `estado` igual a `rechazada_duplicada` y conserve sin cambios la lista recibida. Debe exigir también que una reserva de otra persona, otro libro o otra franja siga siendo aceptable. El contrato de salida debe indicar qué claves devuelve el diccionario en ambos resultados.

### 3. Investigue sin cambiar el producto

Cree `investigacion.md`. Registre evidencia local, con ruta, observación y consecuencia para el cambio:

| Fuente local | Observación verificable | Consecuencia |
|---|---|---|
| `reservas.py` | ... | ... |
| `test_reservas.py` | ... | ... |
| `especificacion.md` | ... | ... |

Añada un apartado `SUPUESTOS_Y_DUDAS:`. Declare, como mínimo, que las reservas son tuplas de tres valores y que el kata no tiene persistencia, concurrencia, notificaciones ni usuarios reales. Si una duda no puede resolverse con los tres archivos locales, márquela como riesgo; no invente una fuente ni consulte datos externos.

### 4. Planifique y fije el límite del cambio

Cree `plan.md` con estas secciones:

```text
HIPOTESIS:
PASO_1_PRUEBA_ROJA:
PASO_2_IMPLEMENTACION_MINIMA:
PASO_3_CONTROLES:
ARCHIVOS_PERMITIDOS: reservas.py, test_reservas.py
ARCHIVOS_DE_EVIDENCIA: especificacion.md, investigacion.md, plan.md, revision-ia.md, decision-humana.md
NO_CAMBIAR: interfaz de la función, datos ficticios de entrada, dependencias, configuración de Git
CRITERIO_DE_PARADA:
```

El plan sólo autoriza modificar `reservas.py` y `test_reservas.py`; los archivos de evidencia documentan el proceso. Una necesidad de cambiar otro archivo exige detenerse, actualizar especificación y plan, y obtener una nueva decisión humana antes de editarlo.

Antes de implementar, compruebe que no hay cambios inesperados:

```sh
git status --short
git diff --check
```

### 5. Produzca una prueba roja (RED)

Añada a `ReservasTest` una prueba para una segunda reserva idéntica. Debe comprobar que el resultado tiene `estado == "rechazada_duplicada"` y que `reservas` permanece igual a la lista inicial. Ejecute:

```sh
python3 -m unittest -v | tee evidencia-red.txt
```

La prueba nueva debe fallar con la línea base. Si pasa, la prueba no demuestra el requisito: corríjala antes de implementar. Conserve la salida, incluyendo el fallo esperado.

### 6. Implemente el cambio mínimo (GREEN)

Modifique únicamente `reservas.py` para detectar una tupla idéntica ya presente. Cuando exista, devuelva exactamente:

```python
{"estado": "rechazada_duplicada", "reservas": reservas}
```

Cuando no exista, preserve el comportamiento de aceptación de la línea base. No cambie la firma de `reservar`, no agregue bibliotecas y no convierta el kata en una base de datos o servicio.

Agregue dos pruebas de protección: una reserva del mismo libro y franja para otra persona, y una reserva de la misma persona y libro en otra franja. Ambas deben ser aceptadas. Ejecute los controles:

```sh
python3 -m unittest -v | tee evidencia-green.txt
python3 -m py_compile reservas.py test_reservas.py
git diff --check
git diff -- reservas.py test_reservas.py | tee diff-acotado.patch
git diff --stat
```

Revise que el *diff* de producto sólo enumere `reservas.py` y `test_reservas.py`, y que `diff-acotado.patch` no incluya secretos, rutas personales ni cambios fuera del radio.

### 7. Registre la crítica de revisión asistida por IA

Cree `revision-ia.md` con la siguiente crítica fija. Es un *fixture* que representa una primera revisión de IA: no es autoridad para aceptar el cambio ni evidencia de que un modelo real revisó el código.

```md
## Crítica de IA simulada

- **Hallazgo alto:** si la implementación devuelve una lista nueva al rechazar, podría incumplir el contrato de conservar la lista recibida; revise identidad/contenido según la especificación.
- **Hallazgo medio:** una comparación de tuplas completas protege la regla actual, pero el kata no modela concurrencia ni persistencia; no afirme que resuelve esos problemas.
- **Hallazgo bajo:** verifique que las tres pruebas de aceptación cubren duplicado, otra persona y otra franja.

## Verificación humana de la crítica
HALLAZGO_ALTO: aceptado / descartado, con evidencia:
HALLAZGO_MEDIO: aceptado / fuera de alcance, con evidencia:
HALLAZGO_BAJO: aceptado / descartado, con evidencia:
LIMITES_DE_LA_REVISION_IA:
USO_REAL_DE_IA: no usado en este kata / herramienta, propósito y verificación:
```

Contraste cada hallazgo con `especificacion.md`, pruebas y *diff*. No cambie el alcance para cubrir concurrencia o persistencia: regístrelas como límites fuera de alcance.

### 8. Tome la decisión humana de integración

Cree `decision-humana.md` con estas etiquetas:

```text
DECISION: integrar / devolver_para_correccion
RESPONSABLE_HUMANO:
CRITERIOS_REVISADOS:
EVIDENCIA_DE_PRUEBAS:
EVIDENCIA_DE_DIFF_ACOTADO:
RESPUESTA_A_REVISION_IA:
RIESGOS_RESIDUALES:
RAZONAMIENTO_DE_LA_DECISION:
```

La persona responsable decide después de leer la especificación, la investigación, el plan, las salidas de prueba y la crítica. Si decide `devolver_para_correccion`, describa el defecto y repita desde el paso correspondiente. Si decide `integrar`, cree un commit local:

```sh
git add reservas.py test_reservas.py especificacion.md investigacion.md plan.md revision-ia.md decision-humana.md
git commit -m "feat: rechazar reservas duplicadas"
git status --short
```

No haga `push`, no abra una solicitud remota y no sustituya la decisión humana por una salida de IA.

## Evidencia esperada

- Kata local con `reservas.py` y `test_reservas.py` sin dependencias externas.
- `especificacion.md`, `investigacion.md` y `plan.md` que conecten necesidad, evidencia local, límite y estrategia de prueba.
- `evidencia-linea-base.txt`, `evidencia-red.txt` y `evidencia-green.txt`, mostrando respectivamente línea base verde, fallo esperado y suite verde.
- `diff-acotado.patch` y salida de `git diff --stat` que permitan auditar el radio de producto.
- `revision-ia.md` con crítica simulada, contraste humano y declaración honesta de uso de IA.
- `decision-humana.md` con aceptación o devolución justificada y riesgos residuales.

## Criterios de aceptación

- [ ] La especificación contiene objetivo, dos criterios observables, caso borde, no objetivo, contrato, riesgo, prueba y radio explícito.
- [ ] La investigación cita sólo los tres archivos locales y distingue observación de supuesto o duda.
- [ ] La prueba duplicada falló antes de la implementación y pasó después de ella.
- [ ] La suite verde incluye duplicado rechazado, primera reserva aceptada, otra persona aceptada y otra franja aceptada.
- [ ] `python3 -m py_compile reservas.py test_reservas.py` y `git diff --check` terminan sin error.
- [ ] El cambio de producto está limitado a `reservas.py` y `test_reservas.py`; no incorpora dependencias, red, credenciales, datos reales ni cambios de interfaz.
- [ ] La crítica de IA simulada fue contrastada; la decisión de integrar o devolver está atribuida a una persona y no a la IA.
- [ ] La decisión reconoce que concurrencia, persistencia y notificaciones están fuera de este kata.

## Reflexión

1. ¿Qué diferencia práctica produjo investigar el código local antes de pedir o aplicar una modificación?
2. ¿Qué habría permitido detectar el *diff* acotado que una suite verde no detecta?
3. ¿Por qué una crítica de IA, aun cuando parece razonable, necesita contraste con contrato, pruebas y alcance?
4. Si el requisito cambiara a impedir duplicados concurrentes, ¿qué nueva especificación, evidencia y decisión arquitectónica serían necesarias antes de editar?

## Rúbrica (20 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Especificación e investigación trazables | 4 | Criterios observables, no objetivo, fuentes locales y supuestos explícitos |
| Plan y radio de cambio gobernados | 3 | Pasos verificables, lista permitida y condición de parada |
| Pruebas RED/GREEN y controles automatizados | 5 | Fallo esperado, suite verde, compilación y `diff --check` sin error |
| Implementación mínima y *diff* acotado | 3 | Sólo dos archivos de producto, contrato preservado y casos alternos cubiertos |
| Crítica de IA, decisión humana y reflexión profesional | 5 | Contraste explícito, responsable, riesgos residuales y razonamiento defendible |

**Nivel de aprobación:** 14/20, con obligatorio en los criterios de pruebas, límite de cambio y decisión humana. No aprueba una entrega con evidencia inventada, una prueba roja ausente o un cambio fuera de radio sin una nueva autorización documentada.

## Cobertura S20–S21

- **S20:** evalúa la etapa de construcción/calidad del SDLC agéntico desde las responsabilidades de desarrollo, QA, arquitectura y revisión humana. Aplica ABP mediante un incremento pequeño que conserva trazabilidad de requisito a evidencia; usa preparación invertida para estudiar M08 antes de la práctica y revisión crítica para contrastar la salida asistida por IA.
- **S21:** ejecuta el marco curricular en M08 y Sprint 4, con RA4: especificación, investigación, plan, cambio verificable, controles automatizados, crítica de IA acotada y decisión humana. Produce artefactos reproducibles, criterios de aceptación y rúbrica evaluable sin servicios externos.
