import streamlit as st
from utils.database import get_history, get_statistics
from utils.disease_info import DISEASE_INFO

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.set_page_config(
    page_title="CabaiCare AI",
    page_icon="🌶️",
    layout="wide"
)

st.sidebar.success("🏠 Menu Beranda")

st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.metric-card {
    background-color: #ffffff;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #ffffff;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.05);
}

.hero {
    background: linear-gradient(
        90deg,
        #ffffff,
        #ffffff
    );
    
    padding: 30px;
    
    border-radius: 20px;
    
    color: 00000;
    
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)


st.markdown("""
<div class="hero">

<h1>🌶 CabaiCare AI</h1>

<h4>
Deteksi Penyakit Tanaman Cabai
Berbasis Artificial Intelligence
</h4>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Ambil data statistik
history = get_history()
stats = get_statistics()

total_deteksi = len(history)

jenis_penyakit = len(DISEASE_INFO)

riwayat_terakhir = "-"

if history:
    riwayat_terakhir = history[0][3]

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <h3>📊 Total Deteksi</h3>
        <h1>{total_deteksi}</h1>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <h3>🌶️ Jenis Penyakit</h3>
        <h1>{jenis_penyakit}</h1>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <h3>📜 Deteksi Terakhir</h3>
        <h1>{riwayat_terakhir}</h1>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
## 📌 Tentang Aplikasi

CabaiCare AI merupakan aplikasi berbasis Artificial Intelligence
yang digunakan untuk mendeteksi penyakit pada tanaman cabai.

### Fitur Utama

✅ Deteksi penyakit dari gambar

✅ Deteksi menggunakan kamera

✅ Riwayat deteksi

✅ Statistik penyakit

✅ Informasi penyakit

✅ Download hasil deteksi
""")

st.markdown("---")

st.caption(
    "CabaiCare AI © 2026 | Deteksi Penyakit Tanaman Cabai Berbasis Artificial Intelligence"
)