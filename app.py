import streamlit as st
import streamlit.components.v1 as components
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
import json

# ---------- CONFIG ----------
st.set_page_config(page_title="⚡ Quantum Integral Navigator", page_icon="🚀", layout="wide")

# ---------- ESTILO NAVE ESPACIAL ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700;900&family=Rajdhani:wght@300;400;500;600;700&family=Share+Tech+Mono&display=swap');
    
    /* Fondo espacial profundo */
    .stApp {
        background: 
            radial-gradient(ellipse at top, #0a0e27 0%, transparent 50%),
            radial-gradient(ellipse at bottom, #1a0a2e 0%, transparent 50%),
            linear-gradient(180deg, #000000 0%, #0a0e27 50%, #000000 100%);
        background-attachment: fixed;
        position: relative;
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image: 
            radial-gradient(2px 2px at 20% 30%, white, transparent),
            radial-gradient(2px 2px at 60% 70%, white, transparent),
            radial-gradient(1px 1px at 50% 50%, white, transparent),
            radial-gradient(1px 1px at 80% 10%, white, transparent),
            radial-gradient(2px 2px at 90% 60%, white, transparent),
            radial-gradient(1px 1px at 33% 80%, white, transparent),
            radial-gradient(1px 1px at 15% 90%, white, transparent);
        background-size: 200% 200%;
        background-position: 0% 0%;
        animation: estrellas 120s linear infinite;
        opacity: 0.6;
        pointer-events: none;
        z-index: 0;
    }
    
    @keyframes estrellas {
        0% { background-position: 0% 0%; }
        100% { background-position: 100% 100%; }
    }
    
    /* Títulos tipo HUD */
    h1 {
        font-family: 'Orbitron', sans-serif !important;
        color: #00ffff !important;
        text-shadow: 
            0 0 10px #00ffff,
            0 0 20px #00ffff,
            0 0 30px #0088ff,
            0 0 40px #0088ff !important;
        letter-spacing: 4px !important;
        font-weight: 900 !important;
        text-transform: uppercase !important;
        position: relative;
        z-index: 2;
    }
    
    h2, h3 {
        font-family: 'Rajdhani', sans-serif !important;
        color: #ff00ff !important;
        text-shadow: 0 0 10px #ff00ff, 0 0 20px #8800ff !important;
        letter-spacing: 2px !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        z-index: 2;
    }
    
    /* Panel principal tipo HUD de nave */
    .hud-panel {
        position: relative;
        background: 
            linear-gradient(135deg, rgba(0, 255, 255, 0.05) 0%, rgba(138, 43, 226, 0.05) 100%),
            rgba(5, 10, 30, 0.85);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 2px solid rgba(0, 255, 255, 0.4);
        border-radius: 4px;
        padding: clamp(1.5rem, 4vw, 3rem);
        margin: 2rem 0;
        box-shadow: 
            0 0 30px rgba(0, 255, 255, 0.3),
            0 0 60px rgba(138, 43, 226, 0.2),
            inset 0 0 40px rgba(0, 255, 255, 0.05);
        overflow: hidden;
        z-index: 2;
        position: relative;
    }
    
    /* Esquinas decorativas tipo HUD */
    .hud-panel::before,
    .hud-panel::after {
        content: '';
        position: absolute;
        width: 30px;
        height: 30px;
        border: 3px solid #00ffff;
        box-shadow: 0 0 10px #00ffff;
    }
    
    .hud-panel::before {
        top: -2px; left: -2px;
        border-right: none;
        border-bottom: none;
    }
    
    .hud-panel::after {
        bottom: -2px; right: -2px;
        border-left: none;
        border-top: none;
    }
    
    /* Línea de escaneo láser */
    .hud-panel .scan-line {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, 
            transparent, 
            #00ffff, 
            #ff00ff, 
            #00ffff, 
            transparent);
        box-shadow: 0 0 15px #00ffff;
        animation: escaneo 4s ease-in-out infinite;
        z-index: 3;
        pointer-events: none;
    }
    
    @keyframes escaneo {
        0%, 100% { top: 0%; opacity: 0; }
        10% { opacity: 1; }
        90% { opacity: 1; }
        50% { top: 100%; }
    }
    
    /* Grid de fondo tipo holograma */
    .hud-panel .grid-bg {
        position: absolute;
        top: 0; left: 0; right: 0; bottom: 0;
        background-image: 
            linear-gradient(rgba(0, 255, 255, 0.03) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0, 255, 255, 0.03) 1px, transparent 1px);
        background-size: 30px 30px;
        pointer-events: none;
        z-index: 1;
    }
    
    /* Contenido del pizarrón */
    .pizarra-content {
        position: relative;
        z-index: 2;
        font-family: 'Share Tech Mono', 'Courier New', monospace;
    }
    
    /* Líneas de contenido */
    .chalk-line {
        color: #e0ffff;
        font-size: clamp(1rem, 2.5vw, 1.3rem);
        margin: clamp(0.8rem, 2vw, 1.5rem) 0;
        text-shadow: 0 0 5px rgba(224, 255, 255, 0.5);
        min-height: 1.5em;
        line-height: 1.6;
        word-wrap: break-word;
        position: relative;
        padding-left: 1.5rem;
        border-left: 2px solid rgba(0, 255, 255, 0.3);
    }
    
    .chalk-line::before {
        content: '▸';
        position: absolute;
        left: 0;
        color: #00ffff;
        text-shadow: 0 0 5px #00ffff;
        animation: pulso 2s infinite;
    }
    
    @keyframes pulso {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.3; }
    }
    
    /* Títulos tipo sistema */
    .chalk-title {
        font-family: 'Orbitron', sans-serif;
        color: #00ffff;
        font-size: clamp(1rem, 2.5vw, 1.3rem);
        font-weight: 700;
        text-shadow: 0 0 10px #00ffff, 0 0 20px #0088ff;
        letter-spacing: 2px;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .chalk-title::before {
        content: '◆';
        color: #ff00ff;
        text-shadow: 0 0 10px #ff00ff;
        animation: rotar 3s linear infinite;
        display: inline-block;
    }
    
    @keyframes rotar {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    /* Resultado final tipo holograma */
    .chalk-result {
        color: #00ff88 !important;
        font-size: clamp(1.2rem, 3vw, 1.6rem) !important;
        font-weight: 700;
        text-shadow: 
            0 0 10px #00ff88,
            0 0 20px #00ff88,
            0 0 30px #00cc66 !important;
        background: linear-gradient(90deg, 
            rgba(0, 255, 136, 0.1), 
            rgba(0, 255, 255, 0.05), 
            rgba(0, 255, 136, 0.1));
        padding: 1rem;
        border-radius: 4px;
        border: 1px solid rgba(0, 255, 136, 0.5);
        border-left: 4px solid #00ff88;
        box-shadow: 
            0 0 20px rgba(0, 255, 136, 0.3),
            inset 0 0 20px rgba(0, 255, 136, 0.05);
        animation: resultadoGlow 2s ease-in-out infinite;
    }
    
    @keyframes resultadoGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 136, 0.3), inset 0 0 20px rgba(0, 255, 136, 0.05); }
        50% { box-shadow: 0 0 30px rgba(0, 255, 136, 0.5), inset 0 0 30px rgba(0, 255, 136, 0.1); }
    }
    
    /* Cursor láser */
    .cursor {
        display: inline-block;
        width: 10px;
        height: 1.3em;
        background: linear-gradient(180deg, #00ffff, #ff00ff);
        margin-left: 3px;
        vertical-align: middle;
        animation: cursorLaser 0.8s infinite;
        box-shadow: 0 0 15px #00ffff, 0 0 25px #ff00ff;
        clip-path: polygon(0 0, 100% 0, 100% 100%, 0 100%);
    }
    
    @keyframes cursorLaser {
        0%, 100% { 
            opacity: 1; 
            box-shadow: 0 0 15px #00ffff, 0 0 25px #ff00ff;
            transform: scaleY(1);
        }
        50% { 
            opacity: 0.5; 
            box-shadow: 0 0 25px #00ffff, 0 0 40px #ff00ff;
            transform: scaleY(1.1);
        }
    }
    
    /* Indicador de estado del sistema */
    .status-bar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.5rem 1rem;
        background: rgba(0, 255, 255, 0.05);
        border: 1px solid rgba(0, 255, 255, 0.3);
        border-radius: 4px;
        margin-bottom: 1rem;
        font-family: 'Share Tech Mono', monospace;
        font-size: clamp(0.7rem, 1.5vw, 0.85rem);
        color: #00ffff;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .status-indicator {
        display: inline-block;
        width: 8px;
        height: 8px;
        background: #00ff88;
        border-radius: 50%;
        box-shadow: 0 0 10px #00ff88;
        animation: blink 1.5s infinite;
        margin-right: 0.5rem;
    }
    
    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.3; }
    }
    
    /* Botones futuristas */
    .stButton>button {
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.1), rgba(255, 0, 255, 0.1)) !important;
        color: #00ffff !important;
        border: 2px solid #00ffff !important;
        font-weight: 700 !important;
        border-radius: 4px !important;
        padding: 0.75rem 1.5rem !important;
        letter-spacing: 2px !important;
        text-transform: uppercase !important;
        transition: all 0.3s ease !important;
        text-shadow: 0 0 10px #00ffff !important;
        box-shadow: 0 0 15px rgba(0, 255, 255, 0.3) !important;
        position: relative !important;
        overflow: hidden !important;
    }
    
    .stButton>button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 255, 255, 0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton>button:hover::before {
        left: 100%;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, rgba(0, 255, 255, 0.2), rgba(255, 0, 255, 0.2)) !important;
        border-color: #ff00ff !important;
        color: #ff00ff !important;
        text-shadow: 0 0 10px #ff00ff !important;
        box-shadow: 0 0 25px rgba(255, 0, 255, 0.5) !important;
        transform: translateY(-2px) !important;
    }
    
    /* Inputs futuristas */
    .stTextInput>div>div>input {
        font-family: 'Share Tech Mono', monospace !important;
        background: rgba(0, 20, 40, 0.8) !important;
        border: 2px solid rgba(0, 255, 255, 0.4) !important;
        border-radius: 4px !important;
        color: #00ffff !important;
        font-size: clamp(0.9rem, 2vw, 1.1rem) !important;
        padding: 0.75rem 1rem !important;
        letter-spacing: 1px !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput>div>div>input:focus {
        border-color: #ff00ff !important;
        box-shadow: 0 0 20px rgba(255, 0, 255, 0.4) !important;
        background: rgba(0, 20, 40, 0.95) !important;
    }
    
    /* Selectbox */
    .stSelectbox>div>div {
        font-family: 'Share Tech Mono', monospace !important;
        background: rgba(0, 20, 40, 0.8) !important;
        border: 2px solid rgba(0, 255, 255, 0.4) !important;
        border-radius: 4px !important;
        color: #00ffff !important;
    }
    
    /* Slider */
    .stSlider>div>div>div>div {
        background: linear-gradient(90deg, #00ffff, #ff00ff) !important;
    }
    
    /* Texto informativo */
    .info-text {
        font-family: 'Share Tech Mono', monospace;
        color: #88ccff;
        font-size: clamp(0.85rem, 2vw, 1rem);
        line-height: 1.6;
        background: rgba(0, 255, 255, 0.03);
        border-left: 3px solid #00ffff;
        padding: 1rem;
        border-radius: 4px;
    }
    
    .info-text code {
        background: rgba(0, 255, 255, 0.1);
        color: #00ffff;
        padding: 0.2rem 0.5rem;
        border-radius: 3px;
        border: 1px solid rgba(0, 255, 255, 0.3);
        font-family: 'Share Tech Mono', monospace;
    }
    
    /* Footer */
    .footer-espacial {
        text-align: center;
        color: #00ffff;
        font-family: 'Orbitron', sans-serif;
        padding: 2rem 0;
        text-shadow: 0 0 10px #00ffff;
        letter-spacing: 3px;
        text-transform: uppercase;
        font-size: clamp(0.7rem, 1.5vw, 0.9rem);
        border-top: 1px solid rgba(0, 255, 255, 0.3);
        margin-top: 3rem;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .hud-panel {
            padding: 1.5rem;
        }
        
        .status-bar {
            flex-direction: column;
            gap: 0.5rem;
            text-align: center;
        }
    }
    
    @media (min-width: 1920px) {
        .hud-panel {
            padding: 4rem;
        }
        
        .chalk-line {
            font-size: 1.5rem;
        }
        
        .chalk-title {
            font-size: 1.6rem;
        }
    }
    
    @media (min-width: 2560px) {
        .hud-panel {
            padding: 5rem;
        }
        
        .chalk-line {
            font-size: 1.8rem;
        }
        
        .chalk-title {
            font-size: 2rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# ---------- PARSER ----------
TRANSFORMS = standard_transformations + (implicit_multiplication_application,)

def parsear_expresion(expr_str):
    x = sp.Symbol('x')
    try:
        expr = parse_expr(expr_str, transformations=TRANSFORMS, local_dict={'x': x})
        return expr, x
    except Exception:
        return None, None

# ---------- DETECCIÓN DE MÉTODO ----------
def detectar_metodo(expr, x):
    if expr.has(sp.log) or expr.has(sp.exp):
        if expr.has(sp.log(x)) or expr.has(sp.exp(x)):
            return "SUSTITUCIÓN CUÁNTICA (u = función interna)"
    if expr.is_Mul:
        args = expr.args
        if any(a.has(sp.log) or a.has(sp.asin) or a.has(sp.atan) for a in args):
            return "INTEGRACIÓN POR PARTES (algoritmo tabular)"
        if any(a.has(sp.sin) or a.has(sp.cos) for a in args):
            if any(a.has(sp.exp) or a.has(sp.log) or a.is_Pow for a in args):
                return "INTEGRACIÓN POR PARTES (algoritmo tabular)"
    if expr.has(sp.sin) or expr.has(sp.cos) or expr.has(sp.tan):
        return "IDENTIDADES TRIGONOMÉTRICAS (matriz de fase)"
    if expr.is_Pow and expr.exp == -1:
        return "FRACCIONES PARCIALES (descomposición espectral)"
    if expr.is_Pow:
        return "SUSTITUCIÓN SIMPLE (transformación lineal)"
    return "INTEGRACIÓN DIRECTA (reglas fundamentales)"

# ---------- GENERADOR DE PASOS ----------
def generar_pasos(expr_str):
    expr, x = parsear_expresion(expr_str)
    if expr is None:
        return None, "❌ ERROR: Expresión no válida. Sintaxis: x**2, sin(x), exp(x), log(x), 1/(x**2+1)"

    metodo = detectar_metodo(expr, x)

    try:
        resultado = sp.integrate(expr, x)
    except Exception:
        resultado = None

    pasos = []
    pasos.append(("🎯 MISIÓN", f"\\(\\int {sp.latex(expr)} \\, dx\\)", False))
    pasos.append(("🔬 ANÁLISIS", metodo, False))

    if "SUSTITUCIÓN CUÁNTICA" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Detectando función interna y su derivada. Iniciando transformación u = f(x).", False))
        pasos.append(("⚡ EJECUCIÓN", "Reemplazando variables y simplificando el sistema en coordenadas u.", False))
    elif "PARTES" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando protocolo: ∫u·dv = u·v − ∫v·du", False))
        pasos.append(("⚡ EJECUCIÓN", "Seleccionando componente u (la que se simplifica al derivar).", False))
    elif "TRIGONOM" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando matriz de identidades trigonométricas para simplificar.", False))
    elif "FRACCIONES" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Descomponiendo función racional en espectro de fracciones parciales.", False))
    else:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando reglas fundamentales de integración directa.", False))

    pasos.append(("📊 TRANSFORMACIÓN", f"\\(\\int {sp.latex(expr)} \\, dx \\longrightarrow \\text{sistema simplificado}\\)", False))

    if resultado is not None and resultado != sp.Integral(expr, x):
        pasos.append(("✅ MISIÓN CUMPLIDA", f"\\({sp.latex(resultado)} + C\\)", True))
    else:
        pasos.append(("⚠️ SIN SOLUCIÓN ANALÍTICA", "La integral requiere métodos numéricos o no tiene forma cerrada.", True))

    return pasos, str(expr)

# ---------- HUD PANEL CON TYPEWRITER ----------
def render_pizarra(pasos, velocidad_ms):
    pasos_json = json.dumps(pasos)

    html = f"""
    <div class="hud-panel">
        <div class="scan-line"></div>
        <div class="grid-bg"></div>
        
        <div class="status-bar">
            <div><span class="status-indicator"></span>SISTEMA ACTIVO</div>
            <div>VELOCIDAD: {velocidad_ms}ms</div>
            <div>PASOS: {{len(pasos)}}</div>
            <div>ESTADO: PROCESANDO</div>
        </div>
        
        <div class="pizarra-content" id="pizarra"></div>
    </div>
    
    <div style="margin-top:2rem; text-align:center;">
        <button onclick="reiniciar()" style="
            font-family: 'Orbitron', sans-serif;
            background: linear-gradient(135deg, rgba(0, 255, 255, 0.1), rgba(255, 0, 255, 0.1));
            color: #00ffff;
            border: 2px solid #00ffff;
            padding: 0.75rem 2rem;
            font-weight: 700;
            cursor: pointer;
            border-radius: 4px;
            font-size: clamp(0.9rem, 2vw, 1.1rem);
            letter-spacing: 2px;
            text-transform: uppercase;
            transition: all 0.3s ease;
            box-shadow: 0 0 15px rgba(0, 255, 255, 0.3);
            text-shadow: 0 0 10px #00ffff;
        " onmouseover="this.style.background='linear-gradient(135deg, rgba(255, 0, 255, 0.2), rgba(0, 255, 255, 0.2))'; this.style.borderColor='#ff00ff'; this.style.color='#ff00ff'; this.style.textShadow='0 0 10px #ff00ff'; this.style.boxShadow='0 0 25px rgba(255, 0, 255, 0.5)'"
           onmouseout="this.style.background='linear-gradient(135deg, rgba(0, 255, 255, 0.1), rgba(255, 0, 255, 0.1))'; this.style.borderColor='#00ffff'; this.style.color='#00ffff'; this.style.textShadow='0 0 10px #00ffff'; this.style.boxShadow='0 0 15px rgba(0, 255, 255, 0.3)'">
            🔄 REINICIAR SECUENCIA
        </button>
    </div>

    <script>
    window.MathJax = {{
        tex: {{ inlineMath: [['\\\\(', '\\\\)']] }},
        svg: {{ fontCache: 'global' }}
    }};
    </script>
    <script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>

    <script>
    const pasos = {pasos_json};
    const VELOCIDAD = {velocidad_ms};
    const pizarra = document.getElementById('pizarra');

    function crearLinea(titulo, contenido, esResultado) {{
        const div = document.createElement('div');
        div.className = 'chalk-line' + (esResultado ? ' chalk-result' : '');

        const tituloDiv = document.createElement('div');
        tituloDiv.className = 'chalk-title';
        tituloDiv.textContent = titulo;
        div.appendChild(tituloDiv);

        const contenidoDiv = document.createElement('div');
        contenidoDiv.className = 'contenido-texto';
        div.appendChild(contenidoDiv);

        const cursor = document.createElement('span');
        cursor.className = 'cursor';
        div.appendChild(cursor);

        return {{ div, contenidoDiv, cursor }};
    }}

    async function escribirCaracterPorCaracter(elemento, texto, cursor) {{
        return new Promise(resolve => {{
            let i = 0;
            const intervalo = setInterval(() => {{
                if (i < texto.length) {{
                    elemento.textContent += texto[i];
                    i++;
                }} else {{
                    clearInterval(intervalo);
                    cursor.remove();
                    resolve();
                }}
            }}, VELOCIDAD);
        }});
    }}

    async function escribirLinea(titulo, contenido, esResultado) {{
        const {{ div, contenidoDiv, cursor }} = crearLinea(titulo, contenido, esResultado);
        pizarra.appendChild(div);
        await escribirCaracterPorCaracter(contenidoDiv, contenido, cursor);

        if (contenido.includes('\\\\(')) {{
            if (window.MathJax && window.MathJax.typesetPromise) {{
                await window.MathJax.typesetPromise([contenidoDiv]);
            }}
        }}
    }}

    async function ejecutarAnimacion() {{
        pizarra.innerHTML = '';
        for (let i = 0; i < pasos.length; i++) {{
            const paso = pasos[i];
            const titulo = paso[0];
            const contenido = paso[1];
            const esResultado = paso[2] || false;
            await escribirLinea(titulo, contenido, esResultado);
            await new Promise(r => setTimeout(r, 600));
        }}
    }}

    function reiniciar() {{
        ejecutarAnimacion();
    }}

    window.addEventListener('load', () => {{
        setTimeout(ejecutarAnimacion, 400);
    }});
    </script>
    """
    components.html(html, height=800, scrolling=True)

# ---------- EJEMPLOS ----------
EJEMPLOS = {
    "Polinómica básica": "x**2 + 3*x + 5",
    "Sustitución cuántica": "2*x*cos(x**2)",
    "Exponencial": "exp(3*x)",
    "Logarítmica": "log(x)",
    "Trigonométrica": "sin(x)*cos(x)",
    "Por partes": "x*exp(x)",
    "Fracciones parciales": "1/(x**2 - 1)",
    "Raíz / potencia": "sqrt(x) + 1/x",
    "Arcoseno": "asin(x)",
    "Racional compleja": "(2*x + 3)/(x**2 + 3*x + 2)",
}

# ---------- INTERFAZ ----------
st.markdown("# 🚀 QUANTUM INTEGRAL NAVIGATOR")
st.markdown("### ✨ Sistema de resolución holográfica de integrales ✨")
st.markdown("---")

col1, col2 = st.columns([2, 1])

with col1:
    entrada = st.text_input(
        "⚡ INGRESA LA FUNCIÓN A INTEGRAR (variable x):",
        placeholder="Ej: x**2 * exp(x)",
        value="x**2 * exp(x)"
    )

with col2:
    st.markdown("**📡 BASE DE DATOS DE MISIONES:**")
    ejemplo_sel = st.selectbox("Selecciona ejemplo", list(EJEMPLOS.keys()))
    if st.button("📥 CARGAR MISIÓN"):
        st.session_state["entrada"] = EJEMPLOS[ejemplo_sel]
        entrada = EJEMPLOS[ejemplo_sel]

st.markdown("---")

st.markdown("**⏱️ VELOCIDAD DE PROCESAMIENTO:**")
vel_col1, vel_col2, vel_col3 = st.columns([1, 2, 1])
with vel_col2:
    velocidad = st.slider(
        "Milisegundos por carácter",
        min_value=20,
        max_value=200,
        value=80,
        step=10,
        help="80ms = velocidad estándar. 200ms = modo didáctico."
    )

st.markdown(f"""
<div class="info-text">
<strong>⚡ MODO ACTUAL:</strong> {'🐢 MODO DIDÁCTICO' if velocidad > 150 else '🚶 MODO ESTÁNDAR' if velocidad > 100 else '✍️ MODO NATURAL' if velocidad > 60 else '⚡ MODO RÁPIDO'} ({velocidad} ms/caracter)
</div>
""", unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
<div class="info-text">
<strong>💡 PROTOCOLO DE SINTAXIS:</strong><br>
• <strong>Potencias:</strong> <code>x**2</code>, <code>x**3</code><br>
• <strong>Funciones trigonométricas:</strong> <code>sin(x)</code>, <code>cos(x)</code>, <code>tan(x)</code><br>
• <strong>Funciones inversas:</strong> <code>asin(x)</code>, <code>acos(x)</code>, <code>atan(x)</code><br>
• <strong>Exponencial y logaritmo:</strong> <code>exp(x)</code>, <code>log(x)</code><br>
• <strong>Raíces:</strong> <code>sqrt(x)</code><br>
• <strong>Multiplicación:</strong> <code>2x</code> o <code>3*x</code>
</div>
""", unsafe_allow_html=True)

if st.button("🚀 INICIAR SECUENCIA DE INTEGRACIÓN", type="primary"):
    pasos, expr_clean = generar_pasos(entrada)
    if pasos is None:
        st.error(expr_clean)
    else:
        render_pizarra(pasos, velocidad)

# Footer
st.markdown(
    '<div class="footer-espacial">🛸 QUANTUM INTEGRAL NAVIGATOR · v4.0 · 2026 · CONECTANDO EL CÁLCULO CON EL FUTURO 🌌</div>',
    unsafe_allow_html=True
)
