import json
import os
from datetime import datetime

# Año actual automático
anio_actual = datetime.now().year

# OPT1: ahora se genera en la raíz del repo (".") y en "en/"
idiomas = [
    {"archivo": "src/contenido_es.json", "carpeta_salida": ".", "codigo": "es"},
    {"archivo": "src/contenido_en.json", "carpeta_salida": "en", "codigo": "en"}
]

css_plantilla = """
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; line-height: 1.6; color: #333; background-color: #f9f9f9; }
header { background-color: #ffffff; padding: 1rem 2rem; box-shadow: 0 2px 4px rgba(0,0,0,0.05); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; }
header .logo { font-size: 1.5rem; color: #2563eb; font-weight: bold; }
nav { display: flex; align-items: center; gap: 1.5rem; }
nav a { text-decoration: none; color: #555; font-weight: 500; transition: color 0.3s; }
nav a:hover { color: #2563eb; }
.selector-idioma { background-color: #2563eb; color: white; padding: 0.4rem 0.8rem; border-radius: 4px; font-size: 0.9rem; font-weight: bold; }
.selector-idioma:hover { background-color: #1d4ed8; color: white; }
main { padding: 2rem; max-width: 900px; margin: 0 auto; }
.hero { text-align: center; padding: 4rem 1rem; }
.hero h1 { font-size: 2rem; margin-bottom: 1.5rem; color: #111; }
.boton-whatsapp { display: inline-block; background-color: #128C7E; color: white; padding: 0.8rem 1.5rem; border-radius: 6px; text-decoration: none; font-weight: bold; font-size: 1.1rem; transition: background-color 0.3s, transform 0.2s; }
.boton-whatsapp:hover { background-color: #075E54; transform: translateY(-2px); }
.cta-secundario { display: block; margin-top: 1rem; color: #555; font-size: 0.95rem; }
.cta-secundario:hover { color: #2563eb; }
.servicios-section { padding: 3rem 1rem; text-align: center; }
.servicios-section h2 { font-size: 1.8rem; margin-bottom: 2rem; color: #111; }
.servicios-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem; }
.servicio-card { background: white; padding: 1.5rem; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.05); text-align: left; border-top: 4px solid #2563eb; }
.servicio-card h3 { font-size: 1.2rem; margin-bottom: 0.5rem; color: #1f2937; }
.servicio-card p { font-size: 0.95rem; color: #4b5563; }
.beneficios-section { padding: 3rem 1rem; text-align: center; background-color: #ffffff; border-radius: 8px; margin: 2rem 0; }
.beneficios-section h2 { font-size: 1.8rem; margin-bottom: 2rem; color: #111; }
.beneficios-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; }
.beneficio-card { padding: 1.5rem; text-align: left; border-left: 4px solid #10b981; background-color: #f0fdf4; border-radius: 4px; }
.beneficio-card h3 { font-size: 1.15rem; margin-bottom: 0.5rem; color: #065f46; }
.beneficio-card p { font-size: 0.95rem; color: #374151; }
footer { text-align: center; padding: 2rem; background-color: #1f2937; color: #9ca3af; font-size: 0.9rem; margin-top: 4rem; }
"""

# OPT1: la raíz usa "estilos.css", la subcarpeta "en" sube un nivel con "../"
def generar_enlace_css(carpeta_salida):
    if carpeta_salida == ".":
        return '<link rel="stylesheet" href="estilos.css">'
    else:
        return '<link rel="stylesheet" href="../estilos.css">'

def generar_enlace_idioma(codigo_idioma_actual):
    if codigo_idioma_actual == "es":
        return '<a href="en/" class="selector-idioma">EN</a>'
    else:
        return '<a href="../" class="selector-idioma">ES</a>'

for idioma in idiomas:
    with open(idioma["archivo"], 'r', encoding='utf-8') as archivo:
        datos = json.load(archivo)

    servicios_html = ""
    for servicio in datos['servicios']:
        servicios_html += f"""
        <div class="servicio-card">
            <h3>{servicio['titulo']}</h3>
            <p>{servicio['descripcion']}</p>
        </div>
        """

    beneficios_html = ""
    for beneficio in datos['beneficios']:
        beneficios_html += f"""
        <div class="beneficio-card">
            <h3>{beneficio['titulo']}</h3>
            <p>{beneficio['descripcion']}</p>
        </div>
        """

    selector_idioma = generar_enlace_idioma(idioma["codigo"])
    enlace_css = generar_enlace_css(idioma["carpeta_salida"])

    html_plantilla = f"""<!DOCTYPE html>
<html lang="{datos['idioma']}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{datos['titulo']}</title>
    {enlace_css}
</head>
<body>
    <header>
        <p class="logo">{datos['titulo']}</p>
        <nav>
            <a href="#inicio">{datos['menu']['inicio']}</a>
            <a href="#servicios">{datos['menu']['servicios']}</a>
            <a href="#contacto">{datos['menu']['contacto']}</a>
            {selector_idioma}
        </nav>
    </header>

    <main>
        <section id="inicio" class="hero">
            <h1>{datos['frase_principal']}</h1>
            <a href="https://wa.me/{datos['whatsapp_numero']}" class="boton-whatsapp" target="_blank" rel="noopener">{datos['whatsapp_texto']}</a>
            <a href="{datos['cta_enlace']}" class="cta-secundario">{datos['cta_texto']}</a>
        </section>

        <section id="servicios" class="servicios-section">
            <h2>{datos['servicios_titulo']}</h2>
            <div class="servicios-grid">
                {servicios_html}
            </div>
        </section>

        <section id="beneficios" class="beneficios-section">
            <h2>{datos['beneficios_titulo']}</h2>
            <div class="beneficios-grid">
                {beneficios_html}
            </div>
        </section>
    </main>

    <footer>
        <p>&copy; {anio_actual} {datos['titulo']}. {datos['footer_texto']}</p>
    </footer>
</body>
</html>"""

    os.makedirs(idioma["carpeta_salida"], exist_ok=True)
    with open(f'{idioma["carpeta_salida"]}/index.html', 'w', encoding='utf-8') as archivo_html:
        archivo_html.write(html_plantilla)

    print(f"✓ Generado: {idioma['carpeta_salida']}/index.html")

# OPT1: el CSS ahora se guarda en la raíz del repo
with open('estilos.css', 'w', encoding='utf-8') as archivo_css:
    archivo_css.write(css_plantilla)

print("✓ Generado: estilos.css")
print(f"\n¡Éxito! Sitio generado en la raíz del repo. Año del footer: {anio_actual}")