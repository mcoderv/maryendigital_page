# PENDIENTE.md — Maryen Digital

## Hecho (vigente)
- Landing page bilingüe (ES/EN) para venta de servicios web.
- Generador Python (`src/generar.py`) que lee JSON de contenido y produce HTML + CSS.
- Contenido separado: `src/contenido_es.json` y `src/contenido_en.json`.
- CSS generado automáticamente (`estilos.css`).
- Verificador estático Python (`chequeo_nombres.py`, no versionado).
- Skill documentada: Cloudflare Email Routing + SMTP2GO + Gmail (no versionada).
- Repo GitHub: [mcoderv/maryendigital_page](https://github.com/mcoderv/maryendigital_page) (el remoto local `mcoderv/maryendigital` redirige ahí); rama de trabajo `feature/landing-md`.
- Documentos de memoria IA en `feature/landing-md`: `AGENTS.md`, `kit-memoria.md` y `PENDIENTE.md`.

## Pendiente
- Definir si `chequeo_nombres.py` debe versionarse o seguir ignorado.
- Decidir si se versionan los materiales de trabajo sin seguimiento: `Borrador textos maryendigital.txt`, `images/imagen referencia1`, `images/web1 ref.jpg` e `images/skills-gemini-frontend-design.md`.
- Confirmar en el panel de Cloudflare la rama de producción y el último deployment (requiere sesión del dueño).

## Decisiones
- D-001: Nivel de memoria Mínimo (solo `PENDIENTE.md`). Proyecto pequeño, una persona. (2026-12-29)
- D-002: La página pública sigue en `main` con "En construcción"; el diseño nuevo se trabaja en `feature/landing-md` y solo se fusiona a `main` al terminar. (2027-01-01)

## Últimos cierres
- 2027-01-01: Verificación de sincronización. La rama local `feature/landing-md` (0e14478) coincide con la remota; `main` (0ac2988) sigue publicando "En construcción" en `maryendigital.com`. Documentos de memoria IA incorporados al repo en `feature/landing-md`.

## Última actualización
2027-01-01
