import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

st.set_page_config(page_title="AgroVision | Smart Agriculture", page_icon="🌱", layout="wide")

# --- Theme ---
st.markdown("""
<style>
:root { --green:#16803c; --deep:#0c3b2e; --mint:#eaf7ef; }
.stApp { background: linear-gradient(180deg,#f6fbf7 0%,#f4f7f5 100%); }
[data-testid="stSidebar"] { background: #103b2e; }
[data-testid="stSidebar"] * { color: #f3fff7 !important; }
.hero { background:linear-gradient(120deg,#103b2e,#1b7545); padding:28px 30px; border-radius:18px; color:white; margin-bottom:20px; }
.hero h1 { color:white; margin:0; font-size:2.2rem; }
.hero p { color:#d7f5df; margin:8px 0 0 0; }
.metric-card { background:white; border:1px solid #e1eee5; padding:18px 20px; border-radius:15px; box-shadow:0 3px 14px rgba(16,59,46,.05); }
.metric-label { color:#647568; font-size:.85rem; }
.metric-value { color:#103b2e; font-size:1.8rem; font-weight:750; margin-top:5px; }
.metric-note { color:#16803c; font-size:.8rem; margin-top:4px; }
.section-title { color:#103b2e; font-weight:700; font-size:1.15rem; margin:10px 0; }
div.stButton > button { background:#16803c; color:white; border:0; border-radius:10px; }
div.stButton > button:hover { background:#0c3b2e; color:white; }
</style>
""", unsafe_allow_html=True)

# Sample dataset, clearly labeled as demo values
crop_data = pd.DataFrame({
    "Crop":["Rice","Wheat","Maize","Cotton","Sugarcane","Groundnut","Millet"],
    "Season":["Kharif","Rabi","Kharif","Kharif","Year-round","Kharif","Kharif"],
    "Soil":["Clay","Loamy","Loamy","Black","Loamy","Sandy loam","Sandy"],
    "Water Need (mm)":[1200,450,600,700,1800,500,350],
    "Demo Yield (t/ha)":[4.2,3.5,5.1,2.1,70.0,1.8,1.4],
})
yield_data = pd.DataFrame({
    "Month":["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"],
    "Demo Yield Index":[62,65,68,70,74,78,82,85,80,76,71,66],
})
st.sidebar.markdown("## 🌱 AgroVision")
st.sidebar.caption("SMART AGRICULTURE PLATFORM")
page = st.sidebar.radio("NAVIGATION", ["Overview","Crop Advisor","Soil & Irrigation","Crop Explorer","About"])
st.sidebar.divider()
st.sidebar.caption("📍 Demo farm • Tamil Nadu, India")
st.sidebar.caption("All figures are sample/demo data.")

def metric(label, value, note):
    st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>', unsafe_allow_html=True)

if page == "Overview":
    st.markdown('<div class="hero"><h1>🌾 AgroVision Dashboard</h1><p>Make smarter farm decisions with crop insights, soil monitoring, and simple analytics.</p></div>', unsafe_allow_html=True)
    c1,c2,c3,c4=st.columns(4)
    with c1: metric("Crops tracked","07","Crop catalogue")
    with c2: metric("Farm status","Healthy","Demo status")
    with c3: metric("Soil moisture","42%","+3% vs. previous reading")
    with c4: metric("Water efficiency","86%","Demo estimate")
    st.markdown('<div class="section-title">Farm analytics</div>', unsafe_allow_html=True)
    left,right=st.columns([1.35,1])
    with left:
        fig=px.line(yield_data,x="Month",y="Demo Yield Index",markers=True,title="Seasonal yield index (demo)",labels={"Demo Yield Index":"Index"})
        fig.update_layout(plot_bgcolor="white",paper_bgcolor="white",font_color="#103b2e")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        soil=pd.DataFrame({"Condition":["Optimal","Needs attention","Low moisture"],"Share":[58,27,15]})
        fig2=px.pie(soil,names="Condition",values="Share",hole=.55,title="Demo soil condition distribution")
        fig2.update_layout(paper_bgcolor="white",font_color="#103b2e")
        st.plotly_chart(fig2,use_container_width=True)
    st.markdown('<div class="section-title">Today’s farm checklist</div>',unsafe_allow_html=True)
    st.checkbox("Check soil moisture before irrigation")
    st.checkbox("Inspect crops for pests or disease")
    st.checkbox("Review local weather before spraying")
    st.checkbox("Record field observations")

elif page == "Crop Advisor":
    st.markdown('<div class="hero"><h1>🌿 Crop Advisor</h1><p>Enter soil parameters to see crops that may suit the conditions.</p></div>',unsafe_allow_html=True)
    st.info("Educational demo only. Recommendations are rule-based and are not a substitute for local agronomist advice or soil testing.")
    with st.form("advisor"):
        a,b,c=st.columns(3)
        with a: nitrogen=st.slider("Nitrogen (N)",0,140,70)
        with b: phosphorus=st.slider("Phosphorus (P)",0,140,45)
        with c: potassium=st.slider("Potassium (K)",0,140,40)
        d,e=st.columns(2)
        with d: ph=st.slider("Soil pH",3.0,10.0,6.5,0.1)
        with e: moisture=st.slider("Soil moisture (%)",0,100,42)
        submitted=st.form_submit_button("✨ Get crop suggestions")
    if submitted:
        suggestions=[]
        if 5.5 <= ph <= 7.5 and moisture >= 35: suggestions.append(("Rice","Suitable demo range for pH/moisture; check water availability."))
        if 6.0 <= ph <= 7.5 and nitrogen >= 40: suggestions.append(("Maize","Potential option; consider season and local variety."))
        if 5.5 <= ph <= 7.0 and potassium >= 25: suggestions.append(("Groundnut","Potential option; verify soil texture and local guidance."))
        if 6.0 <= ph <= 7.8 and moisture < 60: suggestions.append(("Millet","May be considered in lower-water conditions."))
        if not suggestions: suggestions=[("No confident match","Review soil test results and consult local agriculture extension services.")]
        for crop,desc in suggestions:
            st.success(f"**{crop}** — {desc}")

elif page == "Soil & Irrigation":
    st.markdown('<div class="hero"><h1>💧 Soil & Irrigation</h1><p>Explore demo sensor readings and a simple irrigation status.</p></div>',unsafe_allow_html=True)
    x,y,z=st.columns(3)
    with x: metric("Moisture","42%","Demo sensor reading")
    with y: metric("Soil pH","6.5","Demo sensor reading")
    with z: metric("Temperature","28°C","Demo sensor reading")
    moisture=st.slider("Set current moisture level (%)",0,100,42)
    threshold=st.slider("Irrigation threshold (%)",10,70,35)
    if moisture < threshold: st.warning("💦 Demo status: irrigation may be needed. Check the field before watering.")
    else: st.success("🌱 Demo status: moisture is above the selected threshold.")
    st.caption("This page does not connect to physical sensors or control pumps.")

elif page == "Crop Explorer":
    st.markdown('<div class="hero"><h1>📊 Crop Explorer</h1><p>Browse and compare a small sample crop catalogue.</p></div>',unsafe_allow_html=True)
    season=st.selectbox("Filter by season",["All"]+sorted(crop_data["Season"].unique().tolist()))
    filtered=crop_data if season=="All" else crop_data[crop_data["Season"]==season]
    st.dataframe(filtered,use_container_width=True,hide_index=True)
    fig=px.bar(filtered,x="Crop",y="Demo Yield (t/ha)",color="Season",title="Demo crop yield values",labels={"Demo Yield (t/ha)":"Yield (sample t/ha)"})
    fig.update_layout(paper_bgcolor="white",plot_bgcolor="white",font_color="#103b2e")
    st.plotly_chart(fig,use_container_width=True)
    st.download_button("⬇ Download crop data (CSV)",filtered.to_csv(index=False).encode("utf-8"),"agrovision_crop_data.csv","text/csv")

else:
    st.markdown('<div class="hero"><h1>ℹ️ About AgroVision</h1><p>A student mini project demonstrating a dashboard concept for smart agriculture.</p></div>',unsafe_allow_html=True)
    st.subheader("Project details")
    st.write("**Built with:** Python, Streamlit, Pandas, Plotly")
    st.write("**Purpose:** Present sample crop, soil, and irrigation insights in a clean dashboard.")
    st.write("**Limitations:** No live weather API, IoT sensor, or verified agronomic database is connected.")
    st.subheader("Future improvements")
    st.markdown("- Connect a weather API for live forecasts\n- Integrate IoT soil sensors\n- Add multilingual interface\n- Use validated local crop datasets\n- Add farmer login and field records")
    st.caption("Created as an educational portfolio project. Demo values are illustrative, not real farm measurements.")
