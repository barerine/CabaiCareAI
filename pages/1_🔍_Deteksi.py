import streamlit as st
from ultralytics import YOLO
from PIL import Image
import tempfile
from utils.disease_info import DISEASE_INFO
from utils.database import *
from datetime import datetime
import cv2

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.sidebar.success("🔍 Menu Deteksi")

st.set_page_config(
    page_title="Deteksi Penyakit",
    page_icon="🔍",
    layout="wide"
)

st.markdown("""
<style>

.result-card{
    background:#ffffff;
    padding:20px;
    border-radius:15px;
    border-left:6px solid #ffffff;
    margin-top:15px;
    margin-bottom:15px;
}

.info-card{
    background:#ffffff;
    padding:20px;
    border-radius:15px;
    border:1px solid #ffffff;
}

</style>
""", unsafe_allow_html=True)

create_table()

CLASS_MAPPING = {
    "ANTHRACNOSE": "Antraknosa",
    "DOTTED": "Bercak Daun",
    "HEALTHY": "Sehat",
    "MOZAIC": "Mosaik",
    "TRIPS": "Thrips"
}

@st.cache_resource
def load_model():
    return YOLO("model/best.pt")

model = load_model()

st.markdown("""
# 🌿 Deteksi Penyakit Cabai

Unggah gambar atau ambil foto tanaman cabai untuk dianalisis menggunakan Artificial Intelligence.
""")

st.markdown("### 📷 Ambil Foto")

camera_image = st.camera_input(
    "Ambil foto tanaman cabai"
)

st.markdown("---")

uploaded_file = st.file_uploader(
    "Upload gambar tanaman cabai",
    type=["jpg", "jpeg", "png"]
)

image_source = None

if camera_image:
    image_source = camera_image

elif uploaded_file:
    image_source = uploaded_file

if image_source is not None:

    image = Image.open(image_source)

    col1, col2 = st.columns(2)

    with col1:
        st.image(image, caption="Gambar Asli", use_container_width=True)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:

        image.save(tmp.name)

        results = model.predict(
            source=tmp.name,
            conf=0.25
        )

    result = results[0]

    annotated_image = result.plot()

    temp_file = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".jpg"
    )

    cv2.imwrite(
        temp_file.name,
        annotated_image
    )

    with col2:
        st.image(
            annotated_image,
            caption="Hasil Deteksi",
            use_container_width=True
        )

    with open(temp_file.name, "rb") as file:

        downloaded = st.download_button(
            label="📥 Download Hasil Deteksi",
            data=file,
            file_name="hasil_deteksi.jpg",
            mime="image/jpeg"
        )

    if downloaded:
        st.success("Proses download dimulai.")

    if len(result.boxes) > 0:

        best_box = max(
            result.boxes,
            key=lambda x: float(x.conf[0])
        )

        class_id = int(best_box.cls[0])

        class_name = model.names[class_id]

        confidence = float(best_box.conf[0])

        info = DISEASE_INFO[class_name]

        st.markdown(f"""
        <div class="result-card">

        <h2>🌶 Diagnosis Utama</h2>

        <h1>{info['nama']}</h1>

        <h3>📊 Tingkat Keyakinan: {confidence:.2%}</h3>

        </div>
        """, unsafe_allow_html=True)

        if st.button("💾 Simpan ke Riwayat"):

            waktu = datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            )

            save_detection(
                info["nama"],
                confidence,
                waktu
            )

            st.success(
                "Data berhasil disimpan ke riwayat."
            )

        st.markdown(f"""
        <div class="info-card">

        <h3>📖 Informasi Penyakit</h3>

        <b>Gejala:</b><br>
        {info['gejala']}

        <br><br>

        <b>Penanganan:</b><br>
        {info['penanganan']}

        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

st.caption(
    "CabaiCare AI © 2026 | Dibuat untuk Deteksi Penyakit Tanaman Cabai Berbasis Artificial Intelligence"
)