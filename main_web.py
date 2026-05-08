import streamlit as st
import cv2
import os
import numpy as np
import time
from agents.analyzer import IdentificationAgent
from agents.quality_agent import QualityAgent
from services.storage_service import StorageService

st.set_page_config(page_title="Turtle AI: Multi-Agent Pro", layout="wide")

def main():
    st.title("🐢 Turtle AI: Profesyonel Çoklu Ajan Yönetim Sistemi")
    output_dir = "./data/output"
    if not os.path.exists(output_dir): os.makedirs(output_dir)

    if "analyzer" not in st.session_state:
        agent = IdentificationAgent()
        agent.reload_memory(output_dir)
        st.session_state.analyzer = agent
    
    if "quality_agent" not in st.session_state:
        st.session_state.quality_agent = QualityAgent()

    if "uploader_key" not in st.session_state:
        st.session_state.uploader_key = 0

    render_sidebar(output_dir)
    render_archive(output_dir)

# ... (Üst kısımlar aynı) ...

# ... (Üst kısımlar aynı) ...

def render_sidebar(output_dir):
    with st.sidebar:
        st.header("📁 Çoklu Ajan Veri Girişi")
        files = st.file_uploader("Fotoğrafları Seç", accept_multiple_files=True, key=f"u_{st.session_state.uploader_key}")
        
        if files and st.button("Analiz Sürecini Başlat"):
            for f in files:
                img = cv2.imdecode(np.frombuffer(f.read(), np.uint8), 1)
                
                # 1. ADIM: Kalite Kontrol
                is_ok, q_message = st.session_state.quality_agent.check_quality(img)
                if not is_ok:
                    st.error(f"❌ {f.name}: {q_message}")
                    continue
                
                # 2. ADIM: Biyometrik Analiz
                res = st.session_state.analyzer.identify(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), f.name)
                
                # --- GÜNCEL KONTROL: Reddedilen Veriyi Klasörleme ---
                if "Reddedildi" in res:
                    st.error(f"🚫 {f.name} -> {res}")
                    continue # Bu satır çok kritik! Dosyayı ASLA kaydetmez, bir sonrakine geçer.
                
                # ID Ayıklama Mantığı
                if "Yeni Kayit" in res:
                    target_id = res.split("Yeni Kayit:")[1].split("(")[0].strip()
                    st.warning(f"🆕 {f.name} -> {res}")
                else:
                    target_id = res.split("Tanindi:")[1].split("(")[0].strip()
                    st.success(f"🔍 {f.name} -> {res}")
                
                # Kayıt işlemi (Sadece Reddedilmediyse buraya gelir)
                path = os.path.join(output_dir, target_id)
                if not os.path.exists(path): os.makedirs(path)
                cv2.imwrite(os.path.join(path, f"{int(time.time())}_{f.name}"), img)
            
            st.session_state.analyzer.reload_memory(output_dir)
            time.sleep(2)
            st.session_state.uploader_key += 1
            st.rerun()
def render_archive(output_dir):
    st.header("🗂 Biyometrik Arşiv ve Yönetim")
    folders = sorted([f for f in os.listdir(output_dir) if os.path.isdir(os.path.join(output_dir, f))])
    
    if not folders:
        st.info("Sistemde kayıtlı veri bulunamadı. Lütfen sol panelden yükleme yapın.")
        return

    for folder in folders:
        folder_path = os.path.join(output_dir, folder)
        images = sorted([i for i in os.listdir(folder_path) if i.lower().endswith(('.png', '.jpg', '.jpeg'))])
        
        with st.expander(f"🐢 {folder} ({len(images)} Kayıt)"):
            # KLASÖR SEVİYESİNDE GÜNCELLEME
            col_ren, col_del = st.columns([3, 1])
            new_f_name = col_ren.text_input("Klasör İsmini Değiştir:", value=folder, key=f"rf_{folder}")
            
            if col_ren.button("İsmi Kaydet", key=f"bf_{folder}"):
                StorageService.rename_folder(output_dir, folder, new_f_name)
                st.session_state.analyzer.reload_memory(output_dir)
                st.rerun()
            
            if col_del.button("🗑️ Grubu Sil", key=f"df_{folder}"):
                StorageService.delete_resource(folder_path, is_folder=True)
                st.session_state.analyzer.reload_memory(output_dir)
                st.rerun()

            st.divider()

            # FOTOĞRAF SEVİYESİNDE GÜNCELLEME
            if images:
                grid = st.columns(2)
                for idx, img_name in enumerate(images):
                    with grid[idx % 2]:
                        img_p = os.path.join(folder_path, img_name)
                        st.image(img_p, use_container_width=True)
                        
                        # Tekil Fotoğraf İsmi Güncelleme
                        curr_name = "_".join(img_name.split("_")[1:])
                        new_img_n = st.text_input("Dosya Adı:", value=curr_name, key=f"ti_{img_name}")
                        if st.button("Dosya Adını Güncelle", key=f"bi_{img_name}"):
                            StorageService.rename_file(folder_path, img_name, new_img_n)
                            st.rerun()
                        
                        # Başka Klasöre Taşıma
                        others = [f for f in folders if f != folder]
                        dest = st.selectbox("Klasörü Değiştir:", ["Seçiniz..."] + others, key=f"sm_{img_name}")
                        
                        b_m, b_d = st.columns(2)
                        if dest != "Seçiniz..." and b_m.button("Taşı", key=f"bm_{img_name}"):
                            StorageService.move_file(output_dir, folder, dest, img_name)
                            st.rerun()
                        if b_d.button("❌ Dosyayı Sil", key=f"di_{img_name}"):
                            StorageService.delete_resource(img_p)
                            st.rerun()
                        st.write("---")

if __name__ == "__main__":
    main()