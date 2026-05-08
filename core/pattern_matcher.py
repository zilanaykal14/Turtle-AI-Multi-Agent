import cv2

class PatternMatcher:
    """İki kaplumbağa arasındaki benzerliği ölçen sınıf - SOLID: S"""
    def __init__(self):
        # İki özellik setini karşılaştırmak için BFMatcher kullanıyoruz
        self.bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

    def compare(self, desc1, desc2):
        """İki kaplumbağanın dijital imzalarını karşılaştırır"""
        if desc1 is None or desc2 is None:
            return 0
        
        # Noktaları eşleştir
        matches = self.bf.match(desc1, desc2)
        # Benzerlik puanı (ne kadar çok eşleşme, o kadar yüksek benzerlik)
        score = len(matches)
        return score