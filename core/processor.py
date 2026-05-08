import cv2

class ImageProcessor:
    """Görüntü ön işleme sınıfı - SOLID: S (Single Responsibility)"""
    def prepare_image(self, image_path):
        # Fotoğrafı diskten oku
        img = cv2.imread(image_path)
        if img is None:
            print(f"Hata: {image_path} bulunamadı.")
            return None
        
        # Kaplumbağa yüzündeki lekeleri daha net görmek için gri tona çevir[cite: 1]
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        return gray