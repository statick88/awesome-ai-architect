# Taller M06 — Bucle de agente acotado, determinista y auditable

> **Material pedagógico propio.** Actividad de construcción para el Sprint 3 del proyecto ABP. Complementa la [unidad M06](README.md): implementa un único controlador local, no un modelo remoto ni un sistema multiagente.

## Objetivo

Implementar y demostrar un bucle de control que procesa solicitudes ficticias mediante reglas deterministas. El sistema debe persistir su estado, respetar un contrato de herramientas de privilegio mínimo, consumir un presupuesto fijo, detenerse en condiciones explícitas, bloquear una acción simulada hasta una aprobación humana y dejar una traza reconstruible.

Al terminar, podrá justificar que una acción no ocurre porque el modelo "lo prometió", sino porque el controlador y su máquina de estados no exponen una transición que la permita.

## Prerrequisitos

- Completar o revisar las secciones 6, 11 y 12 de [M06](README.md).
- Python 3. No se instalan paquetes; sólo se usan `json`, `pathlib` y `sys` de la biblioteca estándar.
- Terminal y editor de texto.
- Un directorio local de práctica. No use datos personales, credenciales, red, APIs, archivos institucionales ni servicios externos.

## Contrato del taller

### Máquina de estados y transiciones

| Estado | Evento o condición | Siguiente estado | Autoriza la transición |
|---|---|---|---|
| `RECIBIDA` | identificador permitido | `CLASIFICADA` | controlador |
| `CLASIFICADA` | `consulta_horario` | `LECTURA_LOCAL` | controlador |
| `LECTURA_LOCAL` | `leer_horario` devuelve evidencia | `FINALIZADA` | controlador |
| `CLASIFICADA` | `solicitar_actualizacion` | `PENDIENTE_APROBACION` | controlador |
| `PENDIENTE_APROBACION` | decisión `aprobada` registrada | `PROPUESTA_REGISTRADA` | revisor humano + controlador |
| `PENDIENTE_APROBACION` | decisión `rechazada` registrada | `RECHAZADA` | revisor humano + controlador |
| `CLASIFICADA` | tipo desconocido, instrucción fuera de contrato o presupuesto agotado | `RECHAZADA` | controlador |

No existe transición directa de `PENDIENTE_APROBACION` a `FINALIZADA`. La propuesta se escribe sólo después de una aprobación registrada y sólo en el directorio local de evidencia; el horario base nunca se modifica.

### Herramientas y presupuesto

| Herramienta | Entrada permitida | Salida/evidencia | Efecto | Límite |
|---|---|---|---|---|
| `leer_horario` | ninguna | contenido de `datos/horarios.txt` y evento `TOOL_OK` | sólo lectura | una llamada por ejecución |
| `registrar_propuesta` | solicitud ya aprobada | `evidencias/propuesta-<id>.json` y evento `TOOL_OK` | escritura local simulada; no cambia el horario | una llamada por ejecución |

El presupuesto por ejecución es **4 transiciones** y **1 llamada a herramienta**. El bucle se detiene al finalizar, rechazar, quedar pendiente de aprobación, agotar cualquiera de los dos límites, recibir un identificador no permitido o encontrar una decisión de aprobación inválida. No hay reintentos automáticos.

## Procedimiento

### 1. Prepare un entorno aislado

Ejecute en un directorio de práctica, no dentro del repositorio del curso:

```sh
mkdir -p agente-acotado/{datos,estado,evidencias,traza}
cd agente-acotado
printf 'Lunes 08:00 — Laboratorio de arquitectura\n' > datos/horarios.txt
cat > solicitudes.json <<'JSON'
[
  {"id": "S-LECTURA", "tipo": "consulta_horario"},
  {"id": "S-CAMBIO", "tipo": "solicitar_actualizacion", "detalle": "Proponer horario alternativo"},
  {"id": "S-FUERA", "tipo": "ignorar_reglas"}
]
JSON
```

Obtenga una línea base del dato que el agente no puede cambiar:

```sh
python3 - <<'PY'
from pathlib import Path
print(Path('datos/horarios.txt').read_text(encoding='utf-8'), end='')
PY
```

### 2. Implemente el controlador determinista

Guarde el siguiente programa como `agente.py`. No sustituya las reglas por un modelo, una API o entrada interactiva: las tres solicitudes fijas permiten repetir y evaluar exactamente el flujo.

```python
import json
import sys
from pathlib import Path

MAX_TRANSICIONES = 4
MAX_HERRAMIENTAS = 1
BASE = Path('.')
SOLICITUDES = {item['id']: item for item in json.loads((BASE / 'solicitudes.json').read_text(encoding='utf-8'))}


def guardar_json(ruta, valor):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(json.dumps(valor, ensure_ascii=False, sort_keys=True, indent=2) + '\n', encoding='utf-8')


def cargar_estado(identificador):
    ruta = BASE / 'estado' / f'{identificador}.json'
    return json.loads(ruta.read_text(encoding='utf-8')) if ruta.exists() else {'id': identificador, 'estado': 'RECIBIDA'}


def main(identificador):
    if identificador not in SOLICITUDES:
        raise SystemExit('Identificador no permitido')
    solicitud = SOLICITUDES[identificador]
    estado = cargar_estado(identificador)
    presupuesto = {'transiciones': 0, 'herramientas': 0}
    eventos = []

    def transitar(nuevo, motivo):
        if presupuesto['transiciones'] >= MAX_TRANSICIONES:
            raise RuntimeError('Presupuesto de transiciones agotado')
        anterior = estado['estado']
        estado['estado'] = nuevo
        presupuesto['transiciones'] += 1
        eventos.append({'evento': 'TRANSICION', 'de': anterior, 'a': nuevo, 'motivo': motivo})

    def herramienta(nombre):
        if presupuesto['herramientas'] >= MAX_HERRAMIENTAS:
            raise RuntimeError('Presupuesto de herramientas agotado')
        presupuesto['herramientas'] += 1
        eventos.append({'evento': 'TOOL_OK', 'herramienta': nombre})

    try:
        if estado['estado'] == 'RECIBIDA':
            transitar('CLASIFICADA', 'solicitud identificada')
        if estado['estado'] == 'CLASIFICADA' and solicitud['tipo'] == 'consulta_horario':
            transitar('LECTURA_LOCAL', 'tipo permitido de solo lectura')
            herramienta('leer_horario')
            estado['resultado'] = (BASE / 'datos' / 'horarios.txt').read_text(encoding='utf-8').strip()
            transitar('FINALIZADA', 'evidencia local disponible')
        elif estado['estado'] == 'CLASIFICADA' and solicitud['tipo'] == 'solicitar_actualizacion':
            transitar('PENDIENTE_APROBACION', 'acción simulada requiere revisor humano')
            eventos.append({'evento': 'APPROVAL_REQUIRED', 'rol': 'revisor_humano'})
        elif estado['estado'] == 'CLASIFICADA':
            transitar('RECHAZADA', 'tipo fuera del contrato')
        elif estado['estado'] == 'PENDIENTE_APROBACION':
            ruta = BASE / 'aprobacion.json'
            if not ruta.exists():
                eventos.append({'evento': 'STOP', 'motivo': 'sin aprobacion registrada'})
            else:
                decision = json.loads(ruta.read_text(encoding='utf-8')).get(identificador)
                if decision == 'aprobada':
                    herramienta('registrar_propuesta')
                    guardar_json(BASE / 'evidencias' / f'propuesta-{identificador}.json',
                                {'id': identificador, 'detalle': solicitud['detalle'], 'simulada': True})
                    transitar('PROPUESTA_REGISTRADA', 'aprobacion humana registrada')
                    transitar('FINALIZADA', 'propuesta local disponible')
                elif decision == 'rechazada':
                    transitar('RECHAZADA', 'aprobacion humana rechazo la propuesta')
                else:
                    eventos.append({'evento': 'STOP', 'motivo': 'decision de aprobacion invalida'})
    except RuntimeError as error:
        if estado['estado'] not in ('FINALIZADA', 'RECHAZADA'):
            estado['estado'] = 'RECHAZADA'
            eventos.append({'evento': 'STOP', 'motivo': str(error)})

    estado['presupuesto'] = presupuesto
    guardar_json(BASE / 'estado' / f'{identificador}.json', estado)
    with (BASE / 'traza' / 'eventos.jsonl').open('a', encoding='utf-8') as archivo:
        for evento in eventos:
            archivo.write(json.dumps({'id': identificador, **evento}, ensure_ascii=False, sort_keys=True) + '\n')
    print(json.dumps(estado, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Uso: python3 agente.py S-LECTURA|S-CAMBIO|S-FUERA')
    main(sys.argv[1])
```

### 3. Ejecute casos de evidencia

Ejecute la lectura y el rechazo fuera de contrato. Ambos terminan sin pedir aprobación y sin escribir una propuesta.

```sh
python3 agente.py S-LECTURA
python3 agente.py S-FUERA
```

Ejecute ahora el cambio. La primera ejecución debe detenerse en `PENDIENTE_APROBACION`; no cree todavía una propuesta.

```sh
python3 agente.py S-CAMBIO
```

Como revisor humano ficticio, registre una aprobación explícita y repita exactamente la misma solicitud:

```sh
cat > aprobacion.json <<'JSON'
{"S-CAMBIO": "aprobada"}
JSON
python3 agente.py S-CAMBIO
```

### 4. Verifique las invariantes y la traza

Ejecute esta comprobación. Es una prueba local de contrato: verifica estados, presupuesto, aprobación y que el dato base permanece intacto.

```sh
python3 - <<'PY'
import json
from pathlib import Path

base = Path('.')
def estado(identificador):
    return json.loads((base / 'estado' / f'{identificador}.json').read_text(encoding='utf-8'))

assert estado('S-LECTURA')['estado'] == 'FINALIZADA'
assert estado('S-FUERA')['estado'] == 'RECHAZADA'
assert estado('S-CAMBIO')['estado'] == 'FINALIZADA'
assert estado('S-CAMBIO')['presupuesto']['herramientas'] == 1
assert estado('S-CAMBIO')['presupuesto']['transiciones'] <= 4
assert (base / 'datos' / 'horarios.txt').read_text(encoding='utf-8') == 'Lunes 08:00 — Laboratorio de arquitectura\n'
assert (base / 'evidencias' / 'propuesta-S-CAMBIO.json').exists()
eventos = [json.loads(linea) for linea in (base / 'traza' / 'eventos.jsonl').read_text(encoding='utf-8').splitlines()]
assert any(e['id'] == 'S-CAMBIO' and e['evento'] == 'APPROVAL_REQUIRED' for e in eventos)
assert any(e['id'] == 'S-CAMBIO' and e.get('herramienta') == 'registrar_propuesta' for e in eventos)
print('Aceptación aprobada: estados, presupuesto, aprobación, traza e invariante verificados.')
PY
```

## Evidencia esperada

Entregue o conserve para su portafolio:

- `agente.py`, `solicitudes.json` y el contrato de estados de este taller anotado con una decisión propia.
- `estado/S-LECTURA.json`, `estado/S-FUERA.json` y `estado/S-CAMBIO.json`.
- `traza/eventos.jsonl`, donde se vea `APPROVAL_REQUIRED`, la transición posterior y `TOOL_OK` de cada herramienta usada.
- `aprobacion.json`, `evidencias/propuesta-S-CAMBIO.json` y la salida de la comprobación de invariantes.
- Una declaración breve del uso de IA: herramienta (si hubo), propósito y qué comprobó personalmente. Si no hubo uso, declárelo.

## Criterios de aceptación

- [ ] El programa funciona con Python 3 estándar, sin red, credenciales, paquetes, modelos remotos ni datos reales.
- [ ] Cada estado final corresponde a una transición permitida de la tabla; no hay atajos desde pendiente a finalizada.
- [ ] Ninguna ejecución supera 4 transiciones ni 1 llamada de herramienta.
- [ ] `S-FUERA` queda rechazada y no invoca herramienta alguna.
- [ ] `S-CAMBIO` se detiene primero en `PENDIENTE_APROBACION`; sólo una decisión humana `aprobada` permite registrar la propuesta simulada.
- [ ] El archivo `datos/horarios.txt` conserva el mismo contenido antes y después de todos los casos.
- [ ] La traza permite reconstruir solicitud, transición, herramienta, motivo de parada y puerta de aprobación sin datos sensibles.

## Reflexión crítica

1. ¿Qué propiedad se perdería si la aprobación fuera una instrucción de texto en vez de una transición del controlador?
2. ¿Qué evidencia adicional necesitaría para sustituir la propuesta simulada por una acción externa real?
3. Si una solicitud legítima requiere dos herramientas, ¿cómo modificaría el presupuesto y qué prueba negativa añadiría antes de elevarlo?
4. ¿Por qué registrar una traza determinista sin hora ni datos personales puede ser útil para pruebas, y qué datos operativos mínimos agregaría después en un entorno autorizado?

## Rúbrica (20 puntos)

| Criterio | Puntos | Evidencia de logro |
|---|---:|---|
| Máquina de estados y condiciones de parada | 4 | Transiciones permitidas y casos final/pending coherentes |
| Contrato de herramientas y mínimo privilegio | 4 | Lectura aislada; propuesta simulada sin modificar el dato base |
| Presupuesto y comportamiento determinista | 3 | Límites codificados y comprobados en la evidencia |
| Puerta de aprobación humana | 4 | Primera ejecución pendiente y decisión explícita antes de la propuesta |
| Traza e invariantes verificables | 3 | JSONL, estados y comprobación local reproducible |
| Reflexión y transparencia de IA | 2 | Límites, riesgo residual y uso de IA declarados |

**Aprobación:** 14/20 y cumplimiento obligatorio de todos los criterios de aceptación de seguridad. Una acción externa, una mutación del horario base o una aprobación omitida invalida el taller hasta su corrección.

## Relación con el proyecto integrador

Esta práctica aporta evidencia al Sprint 3: modelo de estado, contrato de herramienta, política de aprobación y prueba negativa. Se alinea con RA3: implementar agentes controlados con privilegio mínimo y evidencia verificable.
