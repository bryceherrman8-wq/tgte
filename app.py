import streamlit as st
import yfinance as yf
import pandas as pd
import openai
import smtplib
import plotly.graph_objects as go
from email.message import EmailMessage

# --- SYSTEM ARCHITECTURE ---
st.set_page_config(page_title="TITAN OMNI-OS", layout="wide", page_icon="🌌")

# Ultra-Dark HUD Styling
st.markdown("""
    <style>
    .main { background-color: #050505; color: #00ff41; font-family: 'Courier New', Courier, monospace; }
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] { background-color: #111; border-radius: 5px; color: #00ff41; padding: 10px 20px; }
    .stMetric { background-color: #0a0a0a; border: 1px solid #00ff41; padding: 15px; border-radius: 5px; }
    </style>
    """, unsafe_allow_globals=True)

# --- THE VAULT: SIDEBAR CREDENTIALS ---
with st.sidebar:
    st.title("🛡️ OMNI-CORE ACCESS")
    api_key = st.text_input("Master Neural Key (OpenAI API)", type="password")
    
    st.divider()
    st.header("📡 Global Uplink")
    gmail_addr = st.text_input("Uplink Gmail Address")
    gmail_pass = st.text_input("Gmail App Password", type="password")
    phone_node = st.text_input("SMS Gateway", placeholder="number@vtext.com")
    
    st.divider()
    if api_key:
        st.success("Neural Link: Standby")
    else:
        st.warning("Neural Link: Offline")

# --- THE HIVE MIND ENGINE ---
def hive_mind_query(prompt, persona_type):
    if not api_key: return "⚠️ CONNECTION ERROR: API Key required."
    
    personas = {
        "world_scholar": "You are an entity containing all human knowledge. You speak every language fluently and solve PhD-level math and science instantly.",
        "wealth_architect": "You are a master of global finance. You understand arbitrage, compounding, market psychology, and asset building.",
        "master_engineer": "You are a master of physics and mechanical engineering. You solve complex structural, aerodynamic, and mechanical problems.",
        "life_strategist": "You are an expert in human psychology, peak performance, and leadership."
    }
    
    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "system", "content": personas[persona_type]}, {"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

# --- MAIN INTERFACE ---
tabs = st.tabs(["💎 WEALTH", "⚙️ ENGINEERING", "🌍 SCHOLAR", "👁️ VISION"])

# --- TAB 1: WEALTH ARCHITECT ---
with tabs[0]:
    st.header("💰 Wealth Intelligence")
    col1, col2 = st.columns([1, 2])
    
    with col1:
        asset = st.text_input("Stock/Crypto Ticker", "NVDA").upper()
        if st.button("Deep Quant Scan"):
            ticker = yf.Ticker(asset)
            hist = ticker.history(period="1y")
            curr_price = hist['Close'].iloc[-1]
            st.metric(f"{asset} Price", f"${curr_price:.2f}")
            
            analysis = hive_mind_query(f"Perform a deep analysis on {asset} for long term wealth.", "wealth_architect")
            st.write(analysis)
            
    with col2:
        if asset:
            data = yf.download(asset, period="1y")
            fig = go.Figure(data=[go.Candlestick(x=data.index, open=data['Open'], high=data['High'], low=data['Low'], close=data['Close'])])
            fig.update_layout(template="plotly_dark", title=f"{asset} Velocity")
            st.plotly_chart(fig, use_container_width=True)

# --- TAB 2: TITAN ENGINEERING ---
with tabs[1]:
    st.header("🛠️ Engineering & Applied Physics")
    eng_input = st.text_area("Input technical problems (Mustang/Massimo specs, Aerodynamics, etc.)")
    if st.button("Engage Engineer"):
        st.markdown(hive_mind_query(eng_input, "master_engineer"))

    st.divider()
    st.subheader("Performance Lab")
    c1, c2, c3 = st.columns(3)
    mass = c1.number_input("Weight (lbs)", value=3500)
    hp = c2.number_input("WHP", value=412)
    # 1/4 Mile Estimate
    et = 5.825 * ((mass / hp)**(1/3))
    st.metric("Est. 1/4 Mile ET", f"{et:.2f}s")

# --- TAB 3: WORLD SCHOLAR ---
with tabs[2]:
    st.header("📚 Universal Library")
    mode = st.selectbox("Intelligence Stream", ["Advanced Languages", "Quantum Physics", "Mathematics", "JROTC/Leadership"])
    study_query = st.text_area(f"Ask the Master of {mode}...")
    if st.button("Acquire Knowledge"):
        st.write(hive_mind_query(study_query, "world_scholar"))

# --- TAB 4: NEURAL VISION ---
with tabs[3]:
    st.header("👁️ Vision Scan")
    st.write("Analyze parts, blueprints, or documents via Neural Scan.")
    img_file = st.camera_input("Scanner Active")
    if img_file:
        st.image(img_file)
        st.info("Vision data packet received. Analyzing...")
