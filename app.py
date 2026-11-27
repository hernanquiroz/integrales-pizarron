
import streamlit as st
import sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application

# ---------- CONFIG ----------
st.set_page_config(page_title="⚡ Quantum Integral Navigator", page_icon="🚀", layout="wide")

# ---------- ESTILO ESPACIAL NATIVO ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&display=swap');
    
    .stApp {
        background: radial-gradient(ellipse at top, #0a0e27 0%, transparent 50%), 
                    radial-gradient(ellipse at bottom, #1a0a2e 0%, transparent 50%), 
                    linear-gradient(180deg, #000000 0%, #0a0e27 50%, #000000 100%);
        background-attachment: fixed;
    }
    
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        color: #00ffff !important;
        text-shadow: 0 0 15px #00ffff, 0 0 30px #0088ff !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
    }
    
    .hud-panel {
        background: rgba(5, 10, 30, 0.85);
        backdrop-filter: blur(10px);
        border: 2px solid rgba(0, 255, 255, 0.4);
        border-radius: 8px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.2), inset 0 0 40px rgba(0, 255, 255, 0.05);
    }
    
    .linea-espacial, .resultado-espacial {
        font-family: 'Share Tech Mono', monospace;
        color: #e0ffff;
        font-size: 1.2rem;
        margin: 1.5rem 0;
        padding-left: 1.5rem;
        border-left: 3px solid #00ffff;
        opacity: 0; /* Inicia invisible para la animación */
        animation: fadeInEspacial 1s ease-out forwards;
    }
    
    .resultado-espacial {
        color: #00ff88 !important;
        font-size: 1.4rem !important;
        font-weight: bold;
        border-left-color: #00ff88;
        background: rgba(0, 255, 136, 0.1);
        padding: 1rem;
        border-radius: 4px;
        text-shadow: 0 0 10px #00ff88;
    }
    
    .titulo-espacial {
        font-family: 'Orbitron', sans-serif;
        color: #ff00ff;
        font-size: 1rem;
        margin-bottom: 0.5rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    @keyframes fadeInEspacial {
        from { opacity: 0; transform: translateX(-20px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .stButton>button {
        font-family: 'Orbitron', sans-serif !important;
        background: rgba(0, 255, 255, 0.1) !important;
        color: #00ffff !important;
        border: 2px solid #00ffff !important;
        text-transform: uppercase !important;
        letter-spacing: 2px !important;
        transition: all 0.3s ease !important;
    }
    .stButton>button:hover {
        background: rgba(255, 0, 255, 0.2) !important;
        border-color: #ff00ff !important;
        color: #ff00ff !important;
        box-shadow: 0 0 20px rgba(255, 0, 255, 0.4) !important;
    }
    
    .stTextInput>div>div>input, .stSelectbox>div>div {
        background: rgba(0, 20, 40, 0.8) !important;
        border: 1px solid rgba(0, 255, 255, 0.4) !important;
        color: #00ffff !important;
        font-family: 'Share Tech Mono', monospace !important;
    }
    
    .info-text {
        font-family: 'Share Tech Mono', monospace;
        color: #88ccff;
        background: rgba(0, 255, 255, 0.05);
        border-left: 3px solid #00ffff;
        padding: 1rem;
        border-radius: 4px;
    }
    .info-text code {
        background: rgba(0, 255, 255, 0.15);
        color: #00ffff;
        padding: 0.2rem 0.4rem;
        border-radius: 3px;
    }
</style>
""", unsafe_allow_html=True)

# ---------- LÓGICA MATEMÁTICA ----------
TRANSFORMS = standard_transformations + (implicit_multiplication_application,)

def parsear_expresion(expr_str):
    x = sp.Symbol('x')
    try:
        expr = parse_expr(expr_str, transformations=TRANSFORMS, local_dict={'x': x})
        return expr, x
    except Exception:
        return None, None

def detectar_metodo(expr, x):
    if expr.has(sp.log) or expr.has(sp.exp) and (expr.has(sp.log(x)) or expr.has(sp.exp(x))):
        return "SUSTITUCIÓN CUÁNTICA (u = función interna)"
    if expr.is_Mul:
        args = expr.args
        if any(a.has(sp.log) or a.has(sp.asin) or a.has(sp.atan) for a in args):
            return "INTEGRACIÓN POR PARTES (algoritmo tabular)"
        if any(a.has(sp.sin) or a.has(sp.cos) for a in args) and any(a.has(sp.exp) or a.has(sp.log) or a.is_Pow for a in args):
            return "INTEGRACIÓN POR PARTES (algoritmo tabular)"
    if expr.has(sp.sin) or expr.has(sp.cos) or expr.has(sp.tan):
        return "IDENTIDADES TRIGONOMÉTRICAS (matriz de fase)"
    if expr.is_Pow and expr.exp == -1:
        return "FRACCIONES PARCIALES (descomposición espectral)"
    return "INTEGRACIÓN DIRECTA (reglas fundamentales)"

def generar_pasos(expr_str):
    expr, x = parsear_expresion(expr_str)
    if expr is None:
        return None, "❌ ERROR: Expresión no válida. Usa: x**2, sin(x), exp(x), log(x), 1/(x**2+1)"

    metodo = detectar_metodo(expr, x)
    try:
        resultado = sp.integrate(expr, x)
    except Exception:
        resultado = None

    pasos = []
    pasos.append(("🎯 MISIÓN", rf"\(\int {sp.latex(expr)} \, dx\)"))
    pasos.append(("🔬 ANÁLISIS", metodo))

    if "SUSTITUCIÓN" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Detectando función interna. Iniciando transformación u = f(x)."))
    elif "PARTES" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando protocolo: ∫u·dv = u·v − ∫v·du"))
    elif "TRIGONOM" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando matriz de identidades trigonométricas."))
    elif "FRACCIONES" in metodo:
        pasos.append(("🧠 PROCESAMIENTO", "Descomponiendo en espectro de fracciones parciales."))
    else:
        pasos.append(("🧠 PROCESAMIENTO", "Aplicando reglas fundamentales de integración."))

    pasos.append(("📊 TRANSFORMACIÓN", rf"\(\int {sp.latex(expr)} \, dx \longrightarrow \text{{sistema simplificado}}\)"))

    if resultado is not None and resultado != sp.Integral(expr, x):
        pasos.append(("✅ MISIÓN CUMPLIDA", rf"\({sp.latex(resultado)} + C\)", True))
    else:
        pasos.append(("⚠️ SIN SOLUCIÓN ANALÍTICA", "Requiere métodos numéricos o no tiene forma cerrada.", True))

    return pasos

# ---------- RENDERIZADO SEGURO (Sin JS complejo) ----------
def render_pizarra(pasos):
    st.markdown('<div class="hud-panel">', unsafe_allow_html=True)
    st.markdown('<div style="color:#00ffff; font-family:Orbitron; margin-bottom:1rem; border-bottom:1px solid rgba(0,255,255,0.3); padding-bottom:0.5rem;">📡 REGISTRO DE EJECUCIÓN</div>', unsafe_allow_html=True)
    
    for i, paso in enumerate(pasos):
        titulo = paso[0]
        contenido = paso[1]
        es_resultado = len(paso) > 2 and paso[2]
        clase = "resultado-espacial" if es_resultado else "linea-espacial"
        delay = i * 0.4 # Retraso escalonado para efecto de escritura
        
        st.markdown(f"""
        <div class="{clase}" style="animation-delay: {delay}s;">
            <div class="titulo-espacial">▸ {titulo}</div>
            <div>{contenido}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ---------- INTERFAZ ----------
st.markdown("# 🚀 QUANTUM INTEGRAL NAVIGATOR")
st.markdown("### ✨ Sistema de resolución holográfica de integrales ✨")
st.markdown("---")

col1, col2 = st.columns([2, 1])
with col1:
    entrada = st.text_input("⚡ INGRESA LA FUNCIÓN (variable x):", value="x**2 * exp(x)")
with col2:
    ejemplos = {"Polinómica": "x**2 + 3*x", "Sustitución": "2*x*cos(x**2)", "Por partes": "x*exp(x)", "Fracciones": "1/(x**2 - 1)"}
    sel = st.selectbox("📡 Base de datos", list(ejemplos.keys()))
    if st.button("📥 CARGAR MISIÓN"):
        st.session_state["entrada"] = ejemplos[sel]
        entrada = ejemplos[sel]

st.markdown("---")

if st.button("🚀 INICIAR SECUENCIA", type="primary"):
    pasos = generar_pasos(entrada)
    if pasos is None:
        st.error(entrada) # El mensaje de error ya viene con ❌
    else:
        render_pizarra(pasos)

st.markdown("---")
st.markdown('<div class="info-text"><strong>💡 PROTOCOLO:</strong> <code>x**2</code>, <code>sin(x)</code>, <code>exp(x)</code>, <code>log(x)</code>, <code>sqrt(x)</code></div>', unsafe_allow_html=True)
st.markdown('<div style="text-align:center; color:#00ffff; font-family:Orbitron; padding:2rem 0; text-shadow:0 0 10px #00ffff;">🛸 v4.2 SAFE MODE · 2026 🌌</div>', unsafe_allow_html=True)
