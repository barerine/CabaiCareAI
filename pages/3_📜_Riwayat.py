import streamlit as st
import pandas as pd

from utils.database import (
    get_history,
    clear_history
)

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
<style>

.history-card{
     background: linear-gradient(
        135deg,
        #ffffff,
        #ffffff
    );
    padding:20px;
    border-radius:15px;
    border:1px solid #ffffff;
    box-shadow:0px 2px 8px rgba(0,0,0,0.05);
    text-align:center;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.success("📜 Menu Riwayat")

st.markdown("""
# 📜 Riwayat Deteksi

Lihat seluruh hasil deteksi yang telah disimpan.
""")

history = get_history()

if history:

    st.markdown(f"""
    <div class="history-card">

    <h3>📜 Total Riwayat</h3>

    <h1>{len(history)}</h1>

    </div>
    """, unsafe_allow_html=True)

    data = []

    st.markdown("---")

    for i, item in enumerate(history, start=1):

        data.append({
            "No": i,
            "Penyakit": item[1],
            "Confidence": f"{item[2]:.2%}",
            "Waktu": item[3]
        })

    df = pd.DataFrame(data)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    if st.button(
        "🗑 Hapus Seluruh Riwayat",
        type="primary"
    ):

        clear_history()

        st.success(
            "Riwayat berhasil dihapus."
        )

        st.rerun()

else:

    st.info(
        "Belum ada riwayat deteksi."
    )

st.markdown("---")

st.caption(
    "CabaiCare AI © 2026 | Dibuat untuk Deteksi Penyakit Tanaman Cabai Berbasis Artificial Intelligence"
)

   