import cv2
import numpy as np
#Bu ajan, fotoğrafın çok karanlık veya çok bulanık olup olmadığını kontrol ederek sistemin yanlış sonuç (false positive) üretmesini engeller.
class QualityAgent:
    def __init__(self, blur_threshold=100.0, brightness_threshold=50):
        self.blur_threshold = blur_threshold
        self.brightness_threshold = brightness_threshold

    def check_quality(self, image):
        # 1. Bulanıklık Kontrolü (Laplacian Varyansı)
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        laplacian_var = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # 2. Parlaklık Kontrolü
        avg_brightness = np.mean(gray)
        
        is_clear = laplacian_var > self.blur_threshold
        is_bright = avg_brightness > self.brightness_threshold
        
        if not is_clear:
            return False, f"⚠️ Fotoğraf çok bulanık (Netlik: {laplacian_var:.2f})"
        if not is_bright:
            return False, f"⚠️ Fotoğraf çok karanlık (Parlaklık: {avg_brightness:.2f})"
            
        return True, "✅ Fotoğraf kalitesi analiz için uygun."