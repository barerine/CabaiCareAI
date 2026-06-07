import streamlit as st
import pandas as pd
import plotly.express as px

from utils.database import get_statistics

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
<style>

.stat-card{
    background: linear-gradient(
        135deg,
        #ffffff,
        #ffffff
    );

    padding:20px;

    border-radius:15px;

    border:1px solid #ffffff;

    box-shadow:0px 3px 10px rgba(0,0,0,0.05);

    text-align:center;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.success("📊 Menu Statistik")

st.markdown("""
# 📊 Dashboard Statistik

Analisis hasil deteksi penyakit tanaman cabai.
""")

stats = get_statistics()

if stats:

    df = pd.DataFrame(
        stats,
        columns=["Penyakit", "Jumlah"]
    )

    penyakit_terbanyak = df.loc[
    df["Jumlah"].idxmax(),
    "Penyakit"
    ]

    total_deteksi = df["Jumlah"].sum()

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="stat-card">

        <h3>📊 Total Deteksi</h3>

        <h1>{total_deteksi}</h1>

        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        fig_pie = px.pie(
            df,
            names="Penyakit",
            values="Jumlah",
            title="Distribusi Penyakit"
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    with col2:
        st.markdown(f"""
        <div class="stat-card">

        <h3>🌶 Penyakit Terbanyak</h3>

        <h1>{penyakit_terbanyak}</h1>

        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        fig_bar = px.bar(
            df,
            x="Penyakit",
            y="Jumlah",
            title="Jumlah Deteksi per Penyakit"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

else:

    st.info(
        "Belum ada data statistik."
    )

st.markdown("---")

st.caption(
    "CabaiCare AI © 2026 | Dibuat untuk Deteksi Penyakit Tanaman Cabai Berbasis Artificial Intelligence"
)