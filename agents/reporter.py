import datetime

class ReporterAgent:
    """Raporlayıcı Ajan - Analiz sonuçlarını belgeler ve kaydeder"""
    
    def __init__(self, name="Kayıtçı_Ajan"):
        self.name = name

    def save_result(self, result_data):
        """Analiz sonucunu bir dosyaya tarihle birlikte kaydeder"""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        report_line = f"[{timestamp}] {result_data}\n"
        
        with open("reports/analysis_results.txt", "a") as f:
            f.write(report_line)
        
        print(f"{self.name}: Analiz sonucu başarıyla rapor dosyasına kaydedildi.")