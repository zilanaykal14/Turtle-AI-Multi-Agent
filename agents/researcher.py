import os

class ResearcherAgent:
    """Araştırmacı Ajan - Klasördeki tüm kaplumbağa fotoğraflarını bulur"""
    
    def __init__(self, name="Arastirmaci_Ajan"):
        self.name = name

    def get_all_images(self, folder_path):
        """Klasördeki .jpg, .jpeg ve .png uzantılı tüm dosyaları listeler"""
        valid_extensions = (".jpg", ".jpeg", ".png")
        # Klasördeki dosyaları tara
        all_files = os.listdir(folder_path)
        # Sadece resim olanları seç
        images = [f for f in all_files if f.lower().endswith(valid_extensions)]
        
        print(f"{self.name}: Klasörde {len(images)} adet fotoğraf bulundu.")
        return images