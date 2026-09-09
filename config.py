# -*- coding: utf-8 -*-
"""
CV Değerlendirme Sistemi — Konfigürasyon Dosyası
=================================================
Tüm sabitler, sektör listesi, model ayarları ve sistem parametreleri
bu dosyada merkezi olarak yönetilir.
"""

# ─────────────────────────────────────────────
# Ollama Model Ayarları
# ─────────────────────────────────────────────
# Kullanılacak Ollama modeli. Sisteminizde yüklü olan modeli yazın.
# Örnek: "llama3", "mistral", "gemma2" vb.
OLLAMA_MODEL = "llama3"

# Ollama'nın yerel API adresi (varsayılan port: 11434)
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Ollama sağlık kontrol adresi
OLLAMA_HEALTH_URL = "http://localhost:11434/api/tags"

# ─────────────────────────────────────────────
# Donanım Kısıtlarına Göre Zaman Aşımı Ayarları
# ─────────────────────────────────────────────
# Intel Iris Xe (dahili GPU) ile çalışıldığından yanıt süresi
# 15-40 saniye arasında değişebilir. Güvenlik payı ile 180 saniye.
REQUEST_TIMEOUT = 180  # saniye

# Ollama sağlık kontrol zaman aşımı
HEALTH_CHECK_TIMEOUT = 10  # saniye

# ─────────────────────────────────────────────
# Model Üretim Parametreleri
# ─────────────────────────────────────────────
# temperature: Düşük değer = daha tutarlı, yüksek değer = daha yaratıcı
# num_predict: Üretilecek maksimum token sayısı
MODEL_OPTIONS = {
    "temperature": 0.7,      # Daha gerçekçi ve çeşitli İK yorumları için
    "num_predict": 2048,     # Detaylı analiz için yeterli token
    "top_p": 0.9,            # Çeşitlilik kontrolü
    "repeat_penalty": 1.1,   # Tekrar eden cümleleri azalt
}

# ─────────────────────────────────────────────
# Desteklenen Dosya Formatları
# ─────────────────────────────────────────────
SUPPORTED_FILE_TYPES = ["pdf", "docx"]
MAX_FILE_SIZE_MB = 10  # Maksimum dosya boyutu (MB)

# ─────────────────────────────────────────────
# Sektör Listesi (Türkçe)
# ─────────────────────────────────────────────
# Kullanıcının CV analizi için seçeceği sektörler.
# Yeni sektör eklemek için bu listeye ekleme yapmanız yeterlidir.
SECTORS = [
    "Bilişim / Yazılım",
    "Finans / Bankacılık",
    "Sağlık / Medikal",
    "Eğitim / Akademi",
    "Hukuk",
    "İnşaat / Mühendislik",
    "Pazarlama / Reklam",
    "İnsan Kaynakları",
    "Lojistik / Tedarik Zinciri",
    "Enerji",
    "Turizm / Otelcilik",
    "Medya / İletişim",
    "Perakende / E-ticaret",
    "Üretim / Sanayi",
    "Tarım / Gıda",
]

# ─────────────────────────────────────────────
# Uygulama Bilgileri
# ─────────────────────────────────────────────
APP_TITLE = "📄 CV Değerlendirme Sistemi"
APP_DESCRIPTION = "Profesyonel İK Müdürü perspektifinden CV analizi"
APP_VERSION = "1.0.0"
