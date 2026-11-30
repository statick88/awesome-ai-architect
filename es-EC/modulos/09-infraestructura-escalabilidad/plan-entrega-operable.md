# Plan M09 · Entrega operable sin nube

> **Material pedagógico propio (es-EC).**
>
> **Alineación:** M09, proyecto integrador: sprint 5 (operación); RA5.
>
> **Metodología:** ABP / Elaboración de Proyectos. Preparación invertida con la [unidad M09](README.md), práctica guiada en equipos y revisión/decisión humana antes de liberar.
>
> **Seguridad:** simulación completamente local con Python 3 estándar. No requiere red, cuenta, proveedor cloud, contenedor, paquete, secreto, token ni datos reales. No publique ni ejecute el artefacto fuera de su directorio de práctica.

## Objetivo

Preparar una liberación local de un servicio ficticio de matrícula que sea **operable**: un artefacto versionado, configuración separada del código, supuestos de capacidad explícitos, una puerta de CI simulada y una decisión de reversión verificable. La meta no es desplegar ni demostrar rendimiento real; es dejar evidencia para que una persona pueda decidir si libera, detiene o revierte.

## Prerrequisitos

- Haber completado o leído la [unidad M09](README.md), en especial carga, SLO, capacidad, métricas y condición de revisión.
- Python 3 estándar disponible localmente: `python3 --version`.
- Editor de texto y terminal local.
- Comprender que un artefacto de práctica no es un servicio productivo ni una estimación de capacidad real.

No se necesita una cuenta cloud, Docker, Git remoto, CI externo, datos de matrícula ni una herramienta de IA. Si se usó una IA para redactar, se declara y se contrasta al final; no puede sustituir la decisión de liberación.

## Procedimiento

### 1. Cree el espacio aislado y la estructura de la liberación

Trabaje fuera del repositorio del curso. Use solamente los datos ficticios siguientes:

```sh
mkdir -p ~/plan-entrega-operable/{release,config,evidencia}
cd ~/plan-entrega-operable
```

Cree `release/servicio.py`:

```python
import json
import os
from pathlib import Path


def cargar_configuracion():
    ruta = Path(os.environ.get("CONFIG_RUTA", "config/operacion.json"))
    configuracion = json.loads(ruta.read_text(encoding="utf-8"))
    requeridas = {"version", "max_solicitudes_lote", "slo_latencia_ms", "modo"}
    if set(configuracion) != requeridas:
        raise ValueError("Configuración incompleta o con campos no permitidos")
    if configuracion["modo"] not in {"normal", "espera"}:
        raise ValueError("Modo no permitido")
    if not all(isinstance(configuracion[campo], int) and configuracion[campo] > 0
               for campo in ("max_solicitudes_lote", "slo_latencia_ms")):
        raise ValueError("Los límites deben ser enteros positivos")
    return configuracion


def atender(solicitudes, configuracion):
    if len(solicitudes) > configuracion["max_solicitudes_lote"]:
        return {"estado": "en_espera", "aceptadas": 0}
    if configuracion["modo"] == "espera":
        return {"estado": "en_espera", "aceptadas": 0}
    return {"estado": "aceptada", "aceptadas": len(solicitudes)}


if __name__ == "__main__":
    config = cargar_configuracion()
    print("ARTEFACTO_LISTO version=" + config["version"])
```

El archivo es el **artefacto de liberación** de práctica. Su versión se declara en configuración para que la evidencia pueda relacionar código, configuración y decisión, sin afirmar que sea un empaquetado de producción.

### 2. Separe la configuración del artefacto

Cree `config/operacion.json` con valores ficticios y sin secretos:

```json
{
  "version": "v1-local",
  "max_solicitudes_lote": 3,
  "slo_latencia_ms": 500,
  "modo": "normal"
}
```

No escriba contraseñas, URLs privadas, tokens ni datos de estudiantes. La separación significa que `release/servicio.py` no contiene los límites operativos: los recibe desde `config/operacion.json`. Para probar otra capacidad o activar espera se modifica una copia de configuración, no el artefacto.

### 3. Documente supuestos de capacidad y decisión de liberación

Cree `plan-operacion.md` con todas las etiquetas siguientes, sin marcadores como `[pendiente]`:

```text
ARTEFACTO:
VERSION:
CONFIGURACION:
CARGA_SUPUESTA:
HORIZONTE:
CAPACIDAD_LOTE:
SLO:
METRICA:
UMBRAL_DETENCION:
DEPENDENCIAS:
RIESGO_RESIDUAL:
DECISION_LIBERACION:
RESPONSABLE_HUMANO:
IA_USADA:
```

Use supuestos explícitos, no mediciones inventadas. Por ejemplo, puede declarar que el ejercicio procesa como máximo tres solicitudes ficticias por lote y que una cuarta se deriva a espera. El `SLO:` debe describir el objetivo ficticio de latencia del archivo de configuración; no afirme haber medido 500 ms. En `DEPENDENCIAS:` indique Python 3 y el archivo local de configuración. En `UMBRAL_DETENCION:` describa que una solicitud por encima del lote o el modo `espera` impiden liberar como servicio normal.

`DECISION_LIBERACION:` sólo puede ser `liberar_localmente`, `detener` o `revertir`. Justifique la decisión después de ejecutar la puerta local y la simulación de reversión.

### 4. Cree pruebas deterministas de operación

Cree `pruebas_operacion.py`:

```python
import json
import os
import tempfile
import unittest
from pathlib import Path

from release.servicio import atender, cargar_configuracion


class OperacionTest(unittest.TestCase):
    def setUp(self):
        self.config = {
            "version": "v1-local",
            "max_solicitudes_lote": 3,
            "slo_latencia_ms": 500,
            "modo": "normal",
        }

    def test_acepta_hasta_capacidad_declarada(self):
        resultado = atender(["a", "b", "c"], self.config)
        self.assertEqual({"estado": "aceptada", "aceptadas": 3}, resultado)

    def test_deriva_exceso_sin_aumentar_capacidad(self):
        resultado = atender(["a", "b", "c", "d"], self.config)
        self.assertEqual({"estado": "en_espera", "aceptadas": 0}, resultado)

    def test_modo_espera_detiene_admision(self):
        config_espera = {**self.config, "modo": "espera"}
        self.assertEqual("en_espera", atender(["a"], config_espera)["estado"])

    def test_configuracion_separada_es_valida(self):
        with tempfile.TemporaryDirectory() as directorio:
            ruta = Path(directorio) / "operacion.json"
            ruta.write_text(json.dumps(self.config), encoding="utf-8")
            anterior = os.environ.get("CONFIG_RUTA")
            os.environ["CONFIG_RUTA"] = str(ruta)
            try:
                self.assertEqual(self.config, cargar_configuracion())
            finally:
                if anterior is None:
                    del os.environ["CONFIG_RUTA"]
                else:
                    os.environ["CONFIG_RUTA"] = anterior


if __name__ == "__main__":
    unittest.main(verbosity=2)
```

Las solicitudes `a` a `d` son identificadores sintéticos; no los reemplace por nombres, códigos ni registros reales.

### 5. Simule la puerta de CI local

Cree `ci_local.py`:

```python
from pathlib import Path
import subprocess
import sys

etiquetas = (
    "ARTEFACTO:", "VERSION:", "CONFIGURACION:", "CARGA_SUPUESTA:",
    "HORIZONTE:", "CAPACIDAD_LOTE:", "SLO:", "METRICA:",
    "UMBRAL_DETENCION:", "DEPENDENCIAS:", "RIESGO_RESIDUAL:",
    "DECISION_LIBERACION:", "RESPONSABLE_HUMANO:", "IA_USADA:",
)
texto = Path("plan-operacion.md").read_text(encoding="utf-8")
faltan = [etiqueta for etiqueta in etiquetas if etiqueta not in texto]
if faltan or "[" in texto or "]" in texto:
    raise SystemExit("FALLA_DOCUMENTACION: " + ", ".join(faltan))

resultado = subprocess.run([sys.executable, "-m", "unittest", "-v"], text=True)
if resultado.returncode:
    raise SystemExit("FALLA_CI_LOCAL: no liberar ni revertir sin investigar")
print("CI_LOCAL_APROBADA: documentación y 4 pruebas operativas verificadas")
```

Ejecute la puerta y conserve la salida:

```sh
python3 ci_local.py | tee evidencia/ci-aprobada.txt
python3 release/servicio.py | tee evidencia/artefacto.txt
```

La puerta local prueba únicamente el contrato de este kata: límite de lote, separación de configuración y modo de espera. No mide rendimiento, seguridad, concurrencia, disponibilidad ni capacidad de un proveedor.

### 6. Simule y decida la reversión

Cree una copia de la configuración que representa la liberación anterior segura:

```sh
cp config/operacion.json config/operacion-anterior.json
python3 - <<'PY'
import json
from pathlib import Path
ruta = Path("config/operacion-anterior.json")
config = json.loads(ruta.read_text(encoding="utf-8"))
config["version"] = "v0-local"
config["modo"] = "espera"
ruta.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
PY
CONFIG_RUTA=config/operacion-anterior.json python3 release/servicio.py | tee evidencia/reversion-simulada.txt
```

Cree `decision-reversion.md` con estas etiquetas:

```text
SENAL_DE_REVERSIÓN:
EVIDENCIA_OBSERVADA:
ACCION_LOCAL:
CONFIGURACION_ANTERIOR:
ESTADO_ESPERADO:
VALIDACION_POSTERIOR:
AUTORIZACION_HUMANA:
RIESGO_TRAS_REVERSION:
```

La señal debe basarse en el contrato local, por ejemplo una solicitud que excede el límite o una puerta de CI fallida. `ACCION_LOCAL:` debe indicar el uso de `config/operacion-anterior.json`, nunca un cambio contra una plataforma real. `AUTORIZACION_HUMANA:` identifica quién decide `revertir`; no la delegue a un agente. La validación posterior debe citar `evidencia/reversion-simulada.txt` y esperar `ARTEFACTO_LISTO version=v0-local`.

### 7. Haga revisión de pares y cierre la evidencia

Una persona revisa artefacto, configuración, supuestos y evidencia; otra explica qué condición detendría la liberación. Agregue al final de `plan-operacion.md`:

```text
REVISION_PARES:
HALLAZGO:
RESPUESTA_Y_DECISION:
```

Si usó IA, complete `IA_USADA:` con herramienta, propósito, salida revisada y verificación humana. Si no la usó, escriba `no usada`. Una salida de IA sin contraste es evidencia insuficiente.

## Evidencia esperada

- `release/servicio.py` como artefacto local identificado por versión.
- `config/operacion.json` y `config/operacion-anterior.json`, sin secretos y separados del código.
- `plan-operacion.md` con carga supuesta, SLO, umbral de detención, riesgo y decisión humana.
- `pruebas_operacion.py`, `ci_local.py`, `evidencia/ci-aprobada.txt` y `evidencia/artefacto.txt`.
- `decision-reversion.md` y `evidencia/reversion-simulada.txt` que muestren la decisión y el estado de la configuración anterior.
- Declaración verificable de revisión de pares y de uso/no uso de IA.

## Criterios de aceptación

- [ ] El artefacto local ejecuta e identifica la versión configurada, sin red ni credenciales.
- [ ] La configuración está fuera de `release/`, contiene sólo los cuatro campos permitidos y no incluye secretos ni datos reales.
- [ ] El plan distingue carga asumida de capacidad medida y define SLO, métrica, umbral, dependencia, riesgo y responsable.
- [ ] Las cuatro pruebas pasan y `python3 ci_local.py` informa `CI_LOCAL_APROBADA`.
- [ ] Una solicitud sobre el límite y el modo `espera` producen admisión segura en espera, no una aceptación ficticia.
- [ ] La reversión usa la configuración anterior local, tiene autorización humana y deja evidencia del estado esperado.
- [ ] La evidencia declara límites: no se afirma rendimiento, disponibilidad, seguridad ni despliegue real.
- [ ] La revisión de pares y la declaración de IA conectan evidencia con la decisión final de liberar, detener o revertir.

## Reflexión

1. ¿Qué dato medido necesitaría antes de convertir el supuesto de tres solicitudes por lote en una decisión de producción?
2. ¿Por qué separar configuración de artefacto mejora una reversión, pero no elimina el riesgo de una configuración incorrecta?
3. Si la CI local aprueba y la señal operativa sigue degradada, ¿qué decisión humana tomaría y qué evidencia faltaría?
4. ¿Qué efecto externo requeriría una aprobación distinta de la simulación local y por qué un agente no debería ejecutarlo autónomamente?

## Rúbrica (20 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Artefacto y configuración separada | 4 | Código local identificable, configuración validada y sin secretos | 
| Supuestos de capacidad y operabilidad | 4 | Carga asumida, SLO, métrica, umbral, dependencias y riesgos distinguibles de mediciones | 
| Pruebas y CI simulada | 4 | Cuatro pruebas deterministas y puerta local aprobada | 
| Decisión de reversión segura | 4 | Señal, configuración anterior, autorización humana y validación posterior | 
| Evidencia profesional y gobierno de IA | 4 | Revisión de pares, límites declarados, decisión defendible y uso de IA contrastado | 

**Nivel de aprobación:** 14/20, con obligatorio en pruebas/CI, configuración sin secretos y decisión de reversión humana. No aprueba una entrega que use servicios externos, presente métricas no medidas o delegue la liberación/reversión a una IA.

## Cobertura S20–S21

- **S20:** cubre la etapa de *release* y operación del SDLC agéntico desde arquitectura (supuestos y límites), desarrollo (artefacto), QA (pruebas y CI local), seguridad/operación (configuración sin secretos, admisión segura y reversión) y didáctica ABP. Aplica preparación invertida antes de la práctica, colaboración estructurada durante la revisión y reflexión después de producir evidencia.
- **S21:** implementa el marco curricular en M09 y Sprint 5 con RA5: entrega reproducible, configuración separada, capacidad declarada, puerta de calidad, decisión humana de reversión y evidencia operativa local. Mantiene el proyecto integrador verificable sin nube, credenciales, red ni efectos externos.
