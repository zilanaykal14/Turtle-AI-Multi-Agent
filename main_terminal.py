import cv2
import os
import numpy as np
from core.processor import ImageProcessor
from core.organizer import DataOrganizer
from agents.analyzer import IdentificationAgent
from agents.reporter import ReporterAgent
from agents.researcher import ResearcherAgent

def speak(text):
    """Mac sesli bildirim sistemi"""
    os.system(f'say "{text}" &')

def tr_temizle(metin):
    """OpenCV soru isareti sorununu cozmek icin Turkce karakterleri donusturur"""
    char_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    return metin.translate(char_map)

def main():
    base_path = os.path.dirname(os.path.abspath(__file__))
    input_folder = os.path.join(base_path, "data", "input")
    
    # Ajanlar yukleniyor
    researcher = ResearcherAgent()
    analyzer = IdentificationAgent()
    reporter = ReporterAgent()
    organizer = DataOrganizer()
    processor = ImageProcessor()

    image_list = researcher.get_all_images(input_folder)

    for image_name in image_list:
        image_path = os.path.join(input_folder, image_name)
        img = cv2.imread(image_path)
        
        # Dashboard icin resmi yeniden boyutlandir
        img_display = cv2.resize(img, (500, 500))
        gray_img = processor.prepare_image(image_path)

        if gray_img is not None:
            # Analiz yapiliyor
            id_result = analyzer.identify(gray_img, image_name)
            
            # Turkce karakterleri OpenCV uyumlu hale getir
            id_result_clean = tr_temizle(id_result)
            
            # Sesli bildirim
            if "Tanindi" in id_result_clean:
                speak("Birey tanindi")
                color = (0, 255, 0) # Yesil
            else:
                speak("Yeni kayit")
                color = (0, 165, 255) # Turuncu

            # --- IZLEME PANELI (CANVAS) ---
            canvas = np.zeros((500, 500, 3), dtype="uint8")
            font = cv2.FONT_HERSHEY_SIMPLEX
            
            cv2.putText(canvas, "BIYOMETRIK IZLEME PANELI", (20, 50), cv2.FONT_HERSHEY_TRIPLEX, 0.7, (255, 255, 255), 1)
            cv2.putText(canvas, tr_temizle(f"Guncel Dosya: {image_name}"), (20, 100), font, 0.4, (200, 200, 200), 1)
            cv2.putText(canvas, id_result_clean, (20, 180), font, 0.5, color, 2)
            
            cv2.putText(canvas, "-------------------------", (20, 230), font, 0.5, (100, 100, 100), 1)
            cv2.putText(canvas, "AJAN DURUMLARI:", (20, 270), font, 0.5, (255, 255, 255), 1)
            cv2.putText(canvas, "> Arastirmaci: AKTIF", (30, 310), font, 0.4, (0, 255, 0), 1)
            cv2.putText(canvas, "> Analizci: ISLIYOR", (30, 350), font, 0.4, (0, 255, 0), 1)
            cv2.putText(canvas, "> Kayitci: RAPORLANDI", (30, 390), font, 0.4, (0, 255, 0), 1)

            # Panel ve Goruntuyu Birlestir
            final_view = np.hstack((img_display, canvas))

            # Arşivleme ve Raporlama
            # ID bilgisini temiz metinden ayıkla
            turtle_id = id_result_clean.split(":")[1].split("(")[0].strip() if ":" in id_result_clean else "YENI"
            organizer.archive_image(image_path, turtle_id)
            reporter.save_result(f"{image_name} -> {id_result_clean}")

            # Gosterim
            cv2.imshow("Turtle AI Biometric Dashboard", final_view)
            cv2.moveWindow("Turtle AI Biometric Dashboard", 100, 100)

            print(f"Log: {id_result_clean}")
            key = cv2.waitKey(0)
            if key == 27: break # ESC ile cikis
        
    cv2.destroyAllWindows()
    speak("Analiz tamamlandi")

if __name__ == "__main__":
    main()