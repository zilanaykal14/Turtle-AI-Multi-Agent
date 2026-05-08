# 🐢 Turtle AI: Multi-Agent Biyometrik Tanıma Sistemi

Bu proje, deniz kaplumbağalarını yüz ve kabuk desenlerinden (biyometrik parmak izi) otonom olarak tanıyan, sınıflandıran ve arşivleyen çoklu ajan tabanlı bir yapay zeka sistemidir.

## 🎯 Projenin Amacı
Deniz kaplumbağaları asimetrik pul dizilimlerine sahiptir. Bu proje, kaplumbağaların her iki profilini de öğrenerek, onları doğal ortamlarında çekilen fotoğraflardan %95+ doğrulukla ayırt etmeyi ve veri setini kullanıcı müdahalesi olmadan otonom olarak yönetmeyi amaçlar.

## 🤖 Ajan Mimari Yapısı (Multi-Agent System)
Sistem, görev dağılımı (Separation of Concerns) prensibine göre çalışan iki temel ajandan oluşur:

1. **QualityAgent (Kalite Kontrol Uzmanı):** Yüklenen fotoğrafın netlik, ışık ve çözünürlük değerlerini analiz eder. Düşük kaliteli görselleri biyometrik analize girmeden reddeder.
2. **IdentificationAgent (Biyometrik Analiz Uzmanı):** - **ORB Algoritması** kullanarak her kaplumbağadan 1500 karakteristik nokta çıkarır.
   - **Domain Guard:** Kaplumbağa dışı nesneleri (araba, manzara vb.) düşük benzerlik skoruyla tespit eder ve reddeder.
   - **Dinamik Hafıza:** Kaplumbağanın sağ ve sol profilini `np.vstack` ile tek bir biyometrik imzada birleştirir.

## 🛠️ Teknik Altyapı
- **Algoritma:** ORB (Oriented FAST and Rotated BRIEF)
- **Framework:** Streamlit (Web Arayüzü)
- **Kütüphaneler:** OpenCV, NumPy, Python-OS
- **Yazılım Prensipleri:** SOLID, Clean Code, Otonom Veri Yönetimi

## 📁 Klasör Yapısı
- `core/`: Matematiksel eşleşme algoritmaları (Pattern Matcher).
- `agents/`: Karar verici ajanların (Quality & Identification) mantığı.
- `services/`: Dosya sistemi ve otonom klasörleme (Storage Service).
- `data/output/`: Sistemin otonom olarak oluşturduğu biyometrik arşiv.

## 🚀 Kurulum ve Çalıştırma
1. Repoyu bilgisayarınıza klonlayın:
   ```bash
   git clone [https://github.com/zilanaykal14/Turtle-AI-Multi-Agent.git](https://github.com/zilanaykal14/Turtle-AI-Multi-Agent.git)
