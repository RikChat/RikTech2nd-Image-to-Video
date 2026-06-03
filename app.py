import streamlit as st
from PIL import Image
import time

# Konfigurasi halaman website
st.set_page_config(page_title="RikTech2nd - Image to Video", page_icon="✨", layout="centered")

# Style CSS untuk bikin tampilan makin elegan (Dark Mode Premium)
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    h1 { color: #2cc985; font-family: 'Helvetica', sans-serif; }
    .stButton>button { background-color: #2cc985; color: white; width: 100%; border-radius: 10px; height: 50px; font-weight: bold; }
    .stButton>button:hover { background-color: #1f8f5d; color: white; }
    </style>
    """, unsafe_allow_html=True)

# Header Website
st.title("RikTech2nd ✨")
st.subheader("AI Image to Video Studio")
st.write("Ubah gambar lu menjadi video sinematik dengan mudah lewat HP.")

st.divider()

# Kolom Pengaturan (Sidebar/Menu Atas di HP)
st.write("### ⚙️ Video Settings")
ratio = st.selectbox("Aspect Ratio", ["16:9 (YouTube)", "9:16 (TikTok/Shorts)", "1:1 (Instagram)", "4:3 (Classic)"])
quality = st.selectbox("Video Quality", ["720p (Fast)", "1080p (Full HD)", "2K (High Quality)", "4K (Ultra HD)"])
duration = st.slider("Duration (Seconds)", min_value=3, max_value=15, value=5)
motion = st.select_slider("Motion Strength", options=["Low", "Medium", "High"], value="Medium")

st.divider()

# Area Upload & Preview Gambar
st.write("### 📸 Upload Source Image")
uploaded_file = st.file_uploader("Pilih gambar (PNG, JPG, WEBP)...", type=["png", "jpg", "jpeg", "webp"])

if uploaded_file is not None:
    # Tampilkan Preview Gambar secara Live di Web
    image = Image.open(uploaded_file)
    st.image(image, caption="Preview Gambar Sukses Dimuat", use_container_width=True)
    
    st.divider()
    
    # Tombol Generate
    if st.button("✨ GENERATE VIDEO ✨"):
        with st.spinner("Mengonversi gambar menjadi video premium..."):
            # Simulasi progress bar di web
            progress_bar = st.progress(0)
            for percent_complete in range(100):
                time.sleep(0.03)
                progress_bar.progress(percent_complete + 1)
                
        st.success(f"🎉 Video RikTech2nd Berhasil Dibuat! ({ratio} | {quality})")
        st.balloons()
else:
    st.info("Silakan upload gambar terlebih dahulu untuk mengaktifkan generator video.")
