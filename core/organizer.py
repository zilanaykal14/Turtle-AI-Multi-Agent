import os
import shutil

class DataOrganizer:
    """Arşivleme Sistemi - SOLID: Single Responsibility"""
    def __init__(self, base_output="./data/output"):
        self.base_output = base_output

    def archive_image(self, image_path, turtle_id):
        """Tanımlanan kaplumbağayı kendi klasörüne kopyalar"""
        folder_path = os.path.join(self.base_output, turtle_id)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        
        file_name = os.path.basename(image_path)
        shutil.copy(image_path, os.path.join(folder_path, file_name))