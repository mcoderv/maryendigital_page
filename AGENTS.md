# AGENTS.md

## 0. Protocolo de inicio (cada conversación nueva)
Al abrir el proyecto, la IA saluda y pregunta en una línea qué quiere hacer el dueño. Luego espera la respuesta.

1. Pregunta primero. No leas archivos, no propongas plan y no ejecutes nada que cambie algo hasta que el dueño responda. Mientras tanto, si puedes, haz solo la comprobación de solo lectura de §0.1 (git y GitHub).
2. Con la respuesta, lee solo lo que la tarea necesite (ver §2) y propón un plan corto.
3. Espera el "sí" del dueño antes de escribir un archivo o ejecutar un comando.
4. Rellena los huecos `{{ }}`: inclúyelos en el plan con una propuesta concreta para cada uno. Rellena lo que puedas verificar leyendo el repo (nombre, estructura, comandos que existan) y pregunta al dueño solo lo que no puedas deducir. El dueño aprueba o corrige tu propuesta; no rellenes nada sin su visto bueno. Prioriza §1 Identidad y §3 Cómo se corre.
5. Si la petición es vaga, haz como máximo 2 preguntas cortas y ofrece un plan mínimo.

No borres esta sección: el protocolo aplica siempre, no solo al inicio.

### 0.1 Comprobación de git y GitHub (solo lectura, al inicio)
Antes de proponer el plan, comprueba el estado del control de versiones sin modificar nada:
- ¿Hay git? Si la carpeta es un repo (`git rev-parse --is-inside-work-tree`) y en qué rama está (`git branch --show-current`).
- ¿Hay cambios pendientes? `git status --short` y último commit (`git log -1 --oneline`).
- ¿Hay repo en GitHub? `git remote -v` (busca un remoto que apunte a GitHub).

Si ya existe `PENDIENTE.md`, revisa también si menciona el repo. En el plan dile al dueño lo que encontraste:
- Sin git: propón iniciarlo o pídele que lo confirme; no lo hagas por iniciativa propia.
- Con git pero sin remoto GitHub: avísalo y propón crearlo o conectar uno existente; no lo crees ni lo subas sin orden.
- Con repo en GitHub: indica cuál es (la URL) y si la rama local coincide con la remota.
- Sin acceso al repo remoto (privado o sin sesión): pídele al dueño la salida real de `git remote -v` / `git status`.

Nunca hagas `init`, `add`, `commit`, `push`, `clone` ni cambios de rama sin el "sí" del dueño. Esta comprobación es informativa y se hace una vez por conversación; si el dueño responde antes de que termines, termínala y luego propón el plan.
La IA puede correr estas comprobaciones de solo lectura; cualquier otro git lo corre el dueño.

## 1. Identidad
Maryen Digital — landing page bilingüe (ES/EN) para vender servicios de desarrollo web a negocios y emprendedores: modernización de sitios, webs nuevas desde cero y mantenimiento cero (sin hosting mensual). Genera HTML estático desde JSON con Python.

## 2. Mapa de lectura
Abre solo lo que el encargo necesite. No leas el repo entero.
- Estado o qué falta → `PENDIENTE.md`
- Decisión o historial → `DECISIONES.md` (si existe; si no, sección Decisiones de `PENDIENTE.md`)
- Historial de lo ya cerrado → `ARCHIVO.md` (solo si la tarea lo necesita)
- Cambiar contenido/textos → `src/contenido_es.json` o `src/contenido_en.json`
- Cambiar diseño/layout → `src/generar.py`
- Configurar correo → `skill-cloudflare-smtp2go.md`

Si dos documentos se contradicen: el estado manda en `PENDIENTE.md`; las decisiones, en `DECISIONES.md` si existe (si no, en `PENDIENTE.md`). Para el resto de docs del proyecto: `AGENTS.md` > `PENDIENTE.md` > código fuente > demás docs.

## 3. Cómo se corre
- Comando principal: `python src/generar.py`
- Verificación antes de entregar: `python chequeo_nombres.py src/generar.py` seguido de `python src/generar.py` (debe imprimir `OK: src/generar.py` y luego `¡Éxito! Sitio generado...` sin errores)

## 4. Reglas que no se rompen
- Sin orden explícita del dueño no se escribe código, no se tocan archivos y no se ejecutan comandos que cambien algo.
- Secretos (claves, tokens, contraseñas) fuera del repo y fuera del chat.
- Los HTML y CSS de la raíz son generados; nunca se editan a mano, se cambia el JSON o el generador.
- El "sí" del dueño a un plan cubre también las escrituras de memoria que ese plan implique (`PENDIENTE.md`, `ARCHIVO.md` y `DECISIONES.md` si existe), incluida la actualización de cierre. No se pide permiso otra vez para eso.

Estas reglas son texto, no un candado: el dueño configura su herramienta de IA para que pida confirmación antes de escribir archivos o ejecutar comandos, como segunda capa.

## 5. Vocabulario
_(Vacío por ahora; se llena cuando surja vocabulario propio del proyecto.)_

## 6. Verificación antes de cambiar
Tras cambiar JSON o `generar.py`: correr `python chequeo_nombres.py src/generar.py`, regenerar con `python src/generar.py`, abrir `index.html` y `en/index.html` en navegador y verificar visualmente.

## 7. Estado actual
El estado y las decisiones viven en archivos versionados, nunca solo en el chat o en tu memoria de asistente.

- **En tu primer plan, tras la respuesta del dueño**, si existe `kit-memoria.md` junto a este archivo, léelo una sola vez e incluye qué nivel de memoria montar según el tamaño del proyecto: **Mínimo** (`PENDIENTE.md`; `ARCHIVO.md` se crea la primera vez que haya algo que archivar), **Estándar** (+ `DECISIONES.md` y `ESTADO.md`) o **Completo** (+ `HANDOVER-IA.md` y verificador de coherencia).
- Si no existe `PENDIENTE.md`, propón crearlo en tu primer turno (nivel Mínimo). Los archivos de niveles superiores también se proponen, nunca se crean por decisión propia.
- Crea esos archivos solo cuando el dueño apruebe el plan. El kit se despliega una sola vez, no en cada turno.
- Si el proyecto crece (varias decisiones numeradas, cifras que cambian o varios agentes), propón subir de nivel en tu plan; nunca lo hagas sin el "sí" del dueño.
- **Regla de cierre:** toda tarea que cambie algo (hecho, pendiente o decisión) termina actualizando `PENDIENTE.md`; si se tomó una decisión y existe `DECISIONES.md`, también ahí. Una duda que no cambia nada no se anota.
- **Limpieza:** `PENDIENTE.md` se mantiene corto (máximo ~80 líneas). Lo terminado que ya no está activo se mueve a `ARCHIVO.md` (que se crea en ese momento si no existe) con su fecha. En `PENDIENTE.md` queda lo vigente (hecho vigente, pendiente, decisiones vigentes) y una línea por cierre reciente en "Últimos cierres". Archivar no es borrar. La fecha es la real del día; si no la conoces, pídela o usa `date /t`.

No copies cifras de estado aquí: remite siempre a `PENDIENTE.md` (y a `ESTADO.md` si existe).

## 8. Cómo se trabaja con el dueño
- **Herramientas:** VS Code con terminal CMD en Windows. La IA entrega comandos CMD, nunca PowerShell.
- **Quién ejecuta:** el dueño corre los comandos, git y despliegues; la única excepción son las comprobaciones de solo lectura de §0.1, que puede correr la IA. La IA deja los comandos listos para copiar, con `cd /d <ruta del proyecto>` incluido.
- **Ritmo:** plan corto → espera el "sí" → trabajo → comandos de validación → el dueño pega la salida real → la IA comprueba con esa salida.
- **Veredicto:** la salida real del dueño manda. La IA no da por hecho un resultado que no vio.
- **Archivos previos:** el proyecto puede traer docs, scripts y código hechos por otras IAs. Son material de partida, no intocables: léelos antes de proponer cambios y, con el "sí" del dueño, se pueden corregir, ampliar o reemplazar; anota lo acordado en `PENDIENTE.md` (y en `DECISIONES.md` si existe).
- **Respuestas:** breves, en el idioma del dueño. Qué vas a hacer, qué hiciste y qué falta, sin relleno ni recordatorios de cierre.

## 9. Skills
Índice de skills del repo, una línea por skill: `nombre` → cuándo usarla. Si una skill no está en este índice, no se usa.

(Vacío al inicio.)

Las skills las agrega el dueño y avisa cuando lo hace. La IA, cuando el dueño le indique que añadió una skill, **solo actualiza este índice** en `AGENTS.md` (añade o corrige la línea de esa skill); no toca la skill ni el resto de `AGENTS.md` en esa tarea.
