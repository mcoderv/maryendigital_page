# Kit de arranque de memoria (3 niveles)

Las reglas operativas viven en `AGENTS.md` §7 y mandan; este kit es la guía de montaje inicial.

Qué montar según el tamaño del proyecto. Se ejecuta **una sola vez** al arrancar el proyecto (el dueño o una IA en un paso dedicado). No se repite en cada turno: `AGENTS.md` solo remite a `PENDIENTE.md` (lo vivo) y `ARCHIVO.md` (lo cerrado).

## Resumen rápido
- **Mínimo** (script, PoC): `PENDIENTE.md` (+ `ARCHIVO.md` cuando haya algo que archivar).
- **Estándar** (app o pipeline): + `DECISIONES.md` + `ESTADO.md`.
- **Completo** (equipo + IA continua): + `HANDOVER-IA.md` + verificador.

## Nivel 1 — Mínimo (siempre)
Se arranca con un solo archivo: `PENDIENTE.md` (lo vivo). `ARCHIVO.md` (lo cerrado) se crea la primera vez que haya algo que archivar; hasta entonces no hace falta.

- **`PENDIENTE.md`:** qué está hecho, qué falta, qué se acepta y las decisiones en una línea.
- **Regla:** es la fuente de verdad del estado. Todo lo demás remite aquí.
- **Cuándo basta:** script, prueba de concepto, proyecto de una persona.

Esqueleto mínimo de `PENDIENTE.md`:

```markdown
# PENDIENTE.md — {{NOMBRE_PROYECTO}}

## Hecho (vigente)
- ...

## Pendiente
- ...

## Decisiones
- D-001: {{qué se decidió}} ({{fecha}})

## Últimos cierres
- {{fecha}}: {{qué se cerró}} (detalle en ARCHIVO.md)

## Última actualización
{{YYYY-MM-DD}}
```

Esqueleto de `ARCHIVO.md`:

```markdown
# ARCHIVO.md — {{NOMBRE_PROYECTO}}

Lo terminado que ya no ocupa sitio en PENDIENTE.md. Solo se añade; no se borra. Una línea por cierre:

- {{YYYY-MM-DD}}: {{tarea o hito}} — {{resumen en una línea}}
```

## Cierre y limpieza
- **Regla de cierre:** toda tarea que cambie algo (hecho, pendiente o decisión) termina actualizando `PENDIENTE.md`; si se tomó una decisión, también `DECISIONES.md` (cuando exista). Una duda que no cambia nada no se anota.
- **Tope:** `PENDIENTE.md` se mantiene corto, como máximo unas 80 líneas. Cuando lo supere, o cuando algo terminado ya no esté activo, se mueve a `ARCHIVO.md` (que se crea en ese momento si no existe) con su fecha y un resumen de una línea.
- **Qué queda en `PENDIENTE.md`:** lo vigente (hecho vigente, pendiente, decisiones vigentes) y una línea por cada cierre reciente en "Últimos cierres".
- **Archivar no es borrar:** lo cerrado pasa a `ARCHIVO.md`, que solo crece. Nunca se archiva algo que siga abierto ni una decisión vigente.

## Nivel 2 — Estándar
Añade `DECISIONES.md` y `ESTADO.md` cuando:
- Hay varias decisiones que conviene numerar (`D-001`, `D-002`...).
- Hay cifras que cambian (tests, registros, versiones) y no deben repetirse en varios sitios.

- **`DECISIONES.md`:** cada decisión numerada, con fecha y qué se decidió. Manda si dos documentos chocan.
- **`ESTADO.md`:** único sitio con cifras medidas, siempre con fecha y de dónde salieron. No repite el estado ni las decisiones: remite a `PENDIENTE.md` y enlaza a `DECISIONES.md`.

**Al pasar a Estándar:** mueve las decisiones de `PENDIENTE.md` a `DECISIONES.md` con su número y fecha; en `PENDIENTE.md` queda solo el enlace. Nunca en los dos sitios.

## Nivel 3 — Completo
Añade `HANDOVER-IA.md` y un verificador de coherencia cuando:
- Trabajan varios agentes que no ven el chat del otro.
- Hay auditorías o reglas duras que no se pueden romper.

- **`HANDOVER-IA.md`:** solo lo que no está ya en `AGENTS.md` (en qué punto quedó la sesión, qué sigue, trampas encontradas). Identidad y reglas se enlazan, no se copian.
- **Verificador:** script que comprueba que las cifras y decisiones coinciden entre documentos.

## Regla de oro
El estado se escribe **una** vez: lo vivo en `PENDIENTE.md` y las cifras medidas en `ESTADO.md` si existe. Los demás documentos remiten, nunca copian cifras vivas. Si algo se contradice: estado → `PENDIENTE.md`; decisión → `DECISIONES.md` si existe (si no, `PENDIENTE.md`); cifras → `ESTADO.md` si existe.
