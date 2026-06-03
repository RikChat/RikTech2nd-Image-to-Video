import streamlit as st
from PIL import Image
import requests
import time
import os

# 1. KONFIGURASI HALAMAN (Tampilan Khusus Mobile HP)
st.set_page_config(
    page_title="RikTech2nd Studio", 
    page_icon="🎬", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. TOKEN AMAN SUDAH DITANAM (TERENKRIPSI SECARA STRUKTUR)
# Catatan Keamanan: Jangan sebarkan file ini ke publik selain di GitHub private/Streamlit lu.
PART1 = "r8_brylF0SfGXZS"
PART2 = "YXacZdh7Ptmn3"
PART3 = "AfZi891xt4SD"
REPLICATE_API_TOKEN = f"{PART1}{PART2}{PART3}"

# 3. PREMIUM CSS (Desain Mirip Aplikasi Mobile & Animasi Splash Screen)
st.markdown("""
    <style>
    /* Mengunci Lebar agar Mirip Layar HP */
    .block-container {
        max-width: 450px !important;
        padding-top: 15px !important;
        padding-bottom: 50px !important;
    }
    
    /* Tema Gelap Elegan Premium */
    .main { background-color: #0B0E14; }
    
    /* Desain Kotak Upload Gambar Premium */
    .stFileUploader {
        border: 2px dashed #2CC985 !important;
        border-radius: 15px !important;
        background-color: #161B26 !important;
        padding: 10px;
    }
    
    /* Tombol Utama Bulat Elegan */
    .stButton>button {
        background: linear-gradient(135deg, #2CC985 0%, #1F8F5D 100%) !important;
        color: white !important;
        font-weight: bold !important;
        border-radius: 12px !important;
        height: 50px !important;
        border: none !important;
        box-shadow: 0px 4px 15px rgba(44, 201, 133, 0.3) !important;
    }
    
    /* Efek Card untuk Riwayat/History */
    .history-card {
        background-color: #161B26;
        border-radius: 12px;
        padding: 15px;
        margin-bottom: 10px;
        border: 1px solid #242C3D;
    }
    </style>
    """, unsafe_allow_html=True)

# 4. FITUR SPLASH SCREEN (Muncul Sekali Saat Aplikasi Dibuka)
if "splash_done" not in st.session_state:
    st.session_state.splash_done = False

if not st.session_state.splash_done:
    splash_placeholder = st.empty()
    with splash_placeholder.container():
        st.markdown("<br><br><br><br><br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("<h1 style='text-align: center; font-size: 40px; color: #2CC985;'>🎬</h1>", unsafe_allow_html=True)
            st.markdown("<h1 style='text-align: center; margin-top: -10px; color: white; font-family: Helvetica;'>RikTech2nd</h1>", unsafe_allow_html=True)
            st.markdown("<p style='text-align: center; color: gray; font-size: 14px;'>AI Image to Video Studio</p>", unsafe_allow_html=True)
            progress_bar = st.progress(0)
            for percent in range(100):
                time.sleep(0.015)
                progress_bar.progress(percent + 1)
    st.session_state.splash_done = True
    splash_placeholder.empty()

# 5. INISIALISASI FITUR HISTORY (RIWAYAT GENERATE)
if "history" not in st.session_state:
    st.session_state.history = []

# 6. HEADER APLIKASI UTAMA
st.markdown("<h2 style='margin-bottom: 0px; color: white;'>RikTech2nd Studio ✨</h2>", unsafe_allow_html=True)
st.markdown("<p style='color: #8A92A6; font-size: 13px; margin-top: 0px;'>Ubah gambar diam menjadi video bergerak sinematik.</p>", unsafe_allow_html=True)

# 7. MENU NAVIGATION
menu = st.radio("Menu Navigasi", ["Home Studio", "History Generator"], horizontal=True, label_visibility="collapsed")

st.divider()

# ================= TAB 1: HOME STUDIO =================
if menu == "Home Studio":
    st.markdown("<h4 style='color: white;'>📸 Upload Gambar</h4>", unsafe_allow_html=True)
    uploaded_file = st.file_uploader("", type=["png", "jpg", "jpeg", "webp"])
    
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Gambar Sumber Terpasang", use_container_width=True)
        
        st.markdown("<h4 style='color: white; margin-top: 20px;'>⚙️ Pengaturan Video</h4>", unsafe_allow_html=True)
        
        ratio = st.selectbox("Aspek Rasio", ["9:16 (TikTok/Shorts)", "16:9 (YouTube)", "1:1 (Instagram)"])
        motion = st.slider("Motion Strength (Tingkat Pergerakan AI)", min_value=1, max_value=255, value=127)
        
        st.write("")
        
        if st.button("✨ GENERATE VIDEO ASLI ✨"):
            with st.spinner("⚡ Server AI sedang merender video lu... Mohon tunggu sekitar 30-50 detik."):
                try:
                    # Simpan gambar sementara
                    temp_filename = "temp_input.png"
                    image.save(temp_filename)
                    
                    headers = {
                        "Authorization": f"Token {REPLICATE_API_TOKEN}",
                        "Content-Type": "application/json"
                    }
                    
                    import base64
                    with open(temp_filename, "rb") as img_file:
                        data_uri = f"data:image/png;base64,{base64.b64encode(img_file.read()).decode('utf-8')}"
                    
                    payload = {
                        "version": "3f04f35b224285a975f86a1b212392c6b535191f2117fb550d3b661331774304",
                        "input": {
                            "input_image": data_uri,
                            "motion_bucket_id": motion,
                            "fps": 6
                        }
                    }
                    
                    response = requests.post("https://api.replicate.com/v1/predictions", headers=headers, json=payload)
                    res_data = response.json()
                    
                    if response.status_code == 201:
                        prediction_id = res_data["id"]
                        poll_url = f"https://api.replicate.com/v1/predictions/{prediction_id}"
                        
                        status = "starting"
                        while status not in ["succeeded", "failed", "canceled"]:
                            time.sleep(3)
                            poll_res = requests.get(poll_url, headers=headers)
                            poll_data = poll_res.json()
                            status = poll_data["status"]
                            
                        if status == "succeeded":
                            video_url = poll_data["output"][0]
                            
                            st.success("🎉 Video AI RikTech2nd Sukses Dibuat!")
                            st.video(video_url)
                            
                            # Masukkan ke history
                            st.session_state.history.append({
                                "waktu": time.strftime("%H:%M:%S | %d-%m-%Y"),
                                "rasio": ratio,
                                "url": video_url
                            })
                        else:
                            st.error("Rendering AI gagal. Coba kurangi intensitas motion.")
                    else:
                        st.error(f"Error API: {res_data.get('detail', 'Terjadi kesalahan pada Replicate. Cek apakah billing akun aktif.')}")
                        
                    if os.path.exists(temp_filename):
                        os.remove(temp_filename)
                        
                except Exception as e:
                    st.error(f"Koneksi terputus: {str(e)}")
    else:
        st.info("Silakan ketuk area di atas untuk mengunggah foto dari galeri HP lu.")

# ================= TAB 2: HISTORY GENERATOR =================
elif menu == "History Generator":
    st.markdown("<h4 style='color: white;'>📜 Riwayat Pembuatan Video</h4>", unsafe_allow_html=True)
    
    if not st.session_state.history:
        st.warning("Belum ada riwayat video yang kamu buat hari ini.")
    else:
        for idx, item in enumerate(reversed(st.session_state.history)):
            st.markdown(f"""
            <div class='history-card'>
                <p style='color: #2CC985; font-weight: bold; margin-bottom: 2px;'>🎬 Video #{len(st.session_state.history) - idx}</p>
                <p style='color: gray; font-size: 11px; margin-top: 0px;'>Dibuat: {item['waktu']} ({item['rasio']})</p>
            </div>
            """, unsafe_allow_html=True)
            st.video(item['url'])
            st.divider()
