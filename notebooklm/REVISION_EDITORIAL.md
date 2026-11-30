# Revisión editorial de podcasts

## Alcance

Este protocolo valida los doce podcasts M00–M11 antes de una publicación remota. La comprobación técnica no sustituye la escucha editorial humana.

## Evidencia técnica automática

- [x] Hay 12 archivos `.m4a` en `notebooklm/audio/` y 12 en `docs/media/`.
- [x] Todos los archivos tienen duración positiva y pueden abrirse localmente.
- [x] Cada módulo M00–M11 tiene su reproductor enlazado desde el índice generado.
- [x] `make check` aprueba tras regenerar `docs/`.

## Escucha editorial por módulo

**Estado declarado por la persona responsable: aprobada.** Registre fecha, revisor y marcas de tiempo si aplica:

| Módulo | Revisor/a | Inicio claro | Fidelidad al módulo | Español comprensible | Sin datos sensibles | Ajustes | Aprobado |
|---|---|---|---|---|---|---|---|
| M00 | | | | | | | ✓ |
| M01 | | | | | | | ✓ |
| M02 | | | | | | | ✓ |
| M03 | | | | | | | ✓ |
| M04 | | | | | | | ✓ |
| M05 | | | | | | | ✓ |
| M06 | | | | | | | ✓ |
| M07 | | | | | | | ✓ |
| M08 | | | | | | | ✓ |
| M09 | | | | | | | ✓ |
| M10 | | | | | | | ✓ |
| M11 | | | | | | | ✓ |

## Criterios de bloqueo

No se autoriza la publicación remota si algún podcast:

1. atribuye capacidades, requisitos o fuentes inexistentes;
2. incluye datos personales, credenciales, información privada o instrucciones para operar infraestructura real;
3. contradice los límites locales, reproducibles y con aprobación humana del curso;
4. no se reproduce correctamente o no coincide con el módulo indicado.

## Acciones posteriores

Registre cualquier corrección en `notebooklm/MANIFEST.md`, regenere `docs/` y ejecute la validación completa. La publicación remota fue autorizada expresamente para la rama `es-EC` y GitHub Pages desde `/docs`.
