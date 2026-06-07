import streamlit as st
from utils.disease_info import DISEASE_INFO

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.sidebar.success("ℹ️ Menu Informasi")

st.title("ℹ️ Informasi Penyakit")

for key, value in DISEASE_INFO.items():

    st.subheader(value["nama"])

    st.write(
        f"**Gejala:** {value['gejala']}"
    )

    st.write(
        f"**Penanganan:** {value['penanganan']}"
    )

    st.divider()

st.caption(
    "CabaiCare AI © 2026 | Dibuat untuk Deteksi Penyakit Tanaman Cabai Berbasis Artificial Intelligence"
)