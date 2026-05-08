import cv2
import os
import numpy as np
from core.pattern_matcher import PatternMatcher

class IdentificationAgent:
    """
    Deniz kaplumbağalarını biyometrik özelliklerine göre tanıyan Karar Verici Ajan.
    """
    def __init__(self, name="Analizci_Ajan"):
        self.name = name
        # ORB Algoritması: Kaplumbağa yüzünden 1500 adet karakteristik nokta çıkarır.
        self.orb = cv2.ORB_create(nfeatures=1500) 
        self.matcher = PatternMatcher()
        self.memory = {} 

    def identify(self, gray_image, image_name):
        """
        Yeni gelen fotoğrafı hafızadaki verilerle kıyaslayıp kimlik tespiti yapar.
        """
        # 1. ADIM: Özellik Çıkarımı
        kp, descriptors = self.orb.detectAndCompute(gray_image, None)
        
        # Eğer fotoğraftan hiçbir özellik çıkarılamazsa süreci durdurur.
        if descriptors is None: 
            return f"Hata: {image_name} veri yok."

        # İlk kayıt kontrolü: Hafıza boşsa direkt ilk ID'yi oluştur
        if not self.memory:
            new_id = "KAPLUMBAGA_001"
            self.memory[new_id] = descriptors
            return f"Yeni Kayit: {new_id} (Ilk Kayit)"

        best_match_id = "Hiçbiri"
        highest_ratio = 0
        threshold = 40.0 # Tanıma barajı
        very_low_threshold = 5.0 # Alan Koruması: %5 altı kaplumbağa değildir

        # 3. ADIM: Biyometrik Kıyaslama
        for turtle_id, saved_desc in self.memory.items():
            matches = self.matcher.compare(descriptors, saved_desc)
            ratio = (matches / 1500) * 100 
            
            if ratio > highest_ratio:
                highest_ratio = ratio
                best_match_id = turtle_id

        # --- ALAN KORUMASI (Domain Guard) ---
        # Eğer benzerlik oranı %5'in bile altındaysa (örneğin araba resmi) reddet
        if highest_ratio < very_low_threshold:
            return f"Reddedildi: Goruntu kaplumbaga karakteristiklerini tasimiyor. (Benzerlik: %{highest_ratio:.1f})"

        # 4. ADIM: Karar Verme
        if highest_ratio >= threshold:
            # Benzerlik %40'tan büyükse birey tanınır.
            return f"Tanindi: {best_match_id} (Benzerlik: %{highest_ratio:.1f})"
        else:
            # Benzerlik %40'tan küçük ama %5'ten büyükse yeni kayıttır.
            new_id = f"KAPLUMBAGA_{len(self.memory) + 1:03d}"
            report = f"Yeni Kayit: {new_id} (En Yakin: {best_match_id} - %{highest_ratio:.1f})"
            self.memory[new_id] = descriptors
            return report

    def reload_memory(self, output_dir):
        """
        Dinamik Hafıza: Klasörlerdeki resimleri tarayıp vstack ile hafızayı günceller.
        """
        self.memory = {} 
        if not os.path.exists(output_dir): return
        
        folders = sorted([f for f in os.listdir(output_dir) if os.path.isdir(os.path.join(output_dir, f))])
        
        for folder in folders:
            folder_path = os.path.join(output_dir, folder)
            images = [i for i in os.listdir(folder_path) if i.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            all_descriptors = []
            for img_name in images:
                img_p = os.path.join(folder_path, img_name)
                img = cv2.imread(img_p, 0)
                if img is not None:
                    _, desc = self.orb.detectAndCompute(img, None)
                    if desc is not None:
                        all_descriptors.append(desc)
            
            if all_descriptors:
                self.memory[folder] = np.vstack(all_descriptors) # Çok açılı tanıma