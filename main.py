import sys
import os
import cv2
import numpy as np
from PyQt6.QtWidgets import (QApplication, QMainWindow, QLabel, QVBoxLayout, 
                             QHBoxLayout, QWidget, QPushButton, QFrame)
from PyQt6.QtGui import QImage, QPixmap, QFont
from PyQt6.QtCore import Qt

# Mevcut ajanlarını ve çekirdek yapılarını dahil ediyoruz
from core.processor import ImageProcessor
from agents.analyzer import IdentificationAgent
from agents.researcher import ResearcherAgent

class TurtleDashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zilan Aykal - Deniz Kaplumbagasi Biyometrik AI")
        self.setFixedSize(1100, 700)
        self.setStyleSheet("background-color: #121212; color: #E0E0E0;")
        
        # Ajanları Başlat
        self.researcher = ResearcherAgent()
        self.analyzer = IdentificationAgent()
        self.processor = ImageProcessor()
        self.image_list = self.researcher.get_all_images("./data/input")
        self.current_idx = 0
        
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout()
        
        # --- SOL PANEL: GÖRSEL ALAN ---
        left_layout = QVBoxLayout()
        self.img_label = QLabel("Analiz için butona basiniz...")
        self.img_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.img_label.setFixedSize(600, 500)
        self.img_label.setStyleSheet("border: 2px solid #333; border-radius: 10px; background: #000;")
        left_layout.addWidget(self.img_label)
        
        main_layout.addLayout(left_layout, 2)

        # --- SAĞ PANEL: VERİ VE KONTROL ---
        right_layout = QVBoxLayout()
        
        # Başlık
        title = QLabel("BIYOMETRIK ANALIZ PANELI")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setStyleSheet("color: #00FF00;")
        right_layout.addWidget(title)

        # Bilgi Kartı
        self.info_box = QLabel("Sistem Hazir\nBekleniyor...")
        self.info_box.setFont(QFont("Courier", 14))
        self.info_box.setStyleSheet("background: #1E1E1E; padding: 15px; border-radius: 5px;")
        right_layout.addWidget(self.info_box)

        # Ajan Durumları
        stats = QLabel("AJAN DURUMLARI:\n- Researcher: AKTIF\n- Analyzer: HAZIR\n- Reporter: BEKLEMEDE")
        stats.setStyleSheet("color: #888; font-size: 12px;")
        right_layout.addWidget(stats)

        # Kontrol Butonu
        self.btn_next = QPushButton("SONRAKI ANALIZI BASLAT")
        self.btn_next.setHeight = 60
        self.btn_next.setStyleSheet("""
            QPushButton {
                background-color: #007AFF;
                color: white;
                border-radius: 10px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover { background-color: #0051A8; }
        """)
        self.btn_next.clicked.connect(self.process_next)
        right_layout.addWidget(self.btn_next)

        main_layout.addLayout(right_layout, 1)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def process_next(self):
        if self.current_idx >= len(self.image_list):
            self.info_box.setText("Tum analizler tamamlandi!")
            os.system('say "Analiz bitti" &')
            return

        img_name = self.image_list[self.current_idx]
        img_path = f"./data/input/{img_name}"
        
        # Analiz Süreci
        gray = self.processor.prepare_image(img_path)
        result = self.analyzer.identify(gray, img_name)
        
        # Görüntüyü Arayüze uyarla
        original_img = cv2.imread(img_path)
        original_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB)
        h, w, ch = original_img.shape
        bytes_per_line = ch * w
        qt_img = QImage(original_img.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        self.img_label.setPixmap(QPixmap.fromImage(qt_img).scaled(600, 500, Qt.AspectRatioMode.KeepAspectRatio))

        # Paneli Güncelle
        self.info_box.setText(f"DOSYA: {img_name}\n\nSONUC:\n{result}")
        
        # Sesli Geri Bildirim
        msg = "Tanindi" if "Tanindi" in result else "Yeni kayit"
        os.system(f'say "{msg}" &')

        self.current_idx += 1

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TurtleDashboard()
    window.show()
    sys.exit(app.exec())