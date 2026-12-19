import pandas as pd
import streamlit as st
import plotly.express as px
from eol import my_panel, eol_table, ring_angle, median_install_year
   
from ring import stage_ring


NOW = 2026


# EOL
@st.cache_data                       # load the CSV once, not on every click
def load():
    return pd.read_csv("data/clean/qld_installs_by_year.csv")

inst = load()


#style
st.markdown("""
<style>
.stApp {
  background:
    radial-gradient(circle at 85% -5%, #FFE08A 0%, rgba(255,224,138,0) 45%),
    linear-gradient(180deg, #FFF8EA 0%, #EAF4FF 100%);
}
div[data-testid="stVerticalBlockBorderWrapper"] {      /* st.container(border=True) */
  background: rgba(255,255,255,0.55);
  backdrop-filter: blur(14px);
  border: 1px solid rgba(255,255,255,0.75);
  border-radius: 18px;
  box-shadow: 0 8px 30px rgba(190,140,30,0.15);
}
</style>
""", unsafe_allow_html=True)


st.title("QLD Solar Panel EoL Explorer")

with st.container(border=True):
    postcode = st.number_input("Postcode", 4000, 4999, 4670)
    install_year = st.number_input("Install year", 2001, 2026, 2015)
    life = st.radio("Assumed lifetime (years)", [8, 17, 25], index=1, horizontal=True)



# preview card: slider, status text and ring live together
with st.container(border=True):
    view = st.slider("Preview year", NOW, NOW + 30, NOW)
    res = my_panel(install_year, life, now=view)

    st.metric("Reaches assumed lifetime in", res["eol_year"])
    st.write(res["status"], f"({res['age']} of {life} yrs)")

    local = inst[inst["postcode"] == postcode]
    if local.empty:
        st.warning("No data for this postcode. Try a nearby one.")

    med = None
    median_angle = None
    if not local.empty:
        med = median_install_year(inst, postcode)
        median_angle = ring_angle((view - med) / life)

    st.plotly_chart(
    stage_ring(ring_angle(res["ratio"]), median_angle, view, install_year, med),
    use_container_width=True,
    config={"staticPlot": True},          # NEW: no drag, no zoom, no rotation
)