# 📄 CV Değerlendirme Sistemi

Yapay zeka destekli, tamamen yerel çalışan profesyonel CV analiz aracı. İnsan Kaynakları Müdürü perspektifinden çok yönlü CV değerlendirmeleri yapar.

## 🚀 Özellikler

- **Tamamen Yerel**: İnternet bağlantısı gerektirmez, tüm veriler makinenizde kalır
- **AI Destekli Analiz**: Ollama ile yerel LLM (Llama-3 / Mistral) kullanır
- **PDF & Word Desteği**: `.pdf` ve `.docx` formatlarında CV okuma
- **Sektör Bazlı**: 15 farklı sektör için özelleştirilmiş değerlendirme
- **Profesyonel Çıktı**: Puan, yeşil/kırmızı bayraklar, güçlü yönler ve İK yorumu
- **Modern Arayüz**: Streamlit tabanlı, kullanımı kolay web arayüzü

## 📋 Gereksinimler

- Python 3.9 veya üstü
- [Ollama](https://ollama.ai/) yüklü ve çalışır durumda
- Desteklenen bir LLM modeli (llama3, mistral vb.)

## 🛠️ Kurulum

### 1. Python Ortamı Oluşturma (Önerilen)

```bash
# Sanal ortam oluştur
python -m venv venv

# Sanal ortamı aktifleştir (Windows)
venv\Scripts\activate

# Sanal ortamı aktifleştir (macOS/Linux)
source venv/bin/activate
```

### 2. Bağımlılıkları Yükleme

```bash
pip install -r requirements.txt
```

### 3. Ollama Kurulumu

1. [ollama.ai](https://ollama.ai/) adresinden Ollama'yı indirin ve kurun
2. Bir model indirin:

```bash
# Llama 3 (önerilen)
ollama pull llama3

# veya Mistral
ollama pull mistral
```

3. Ollama'nın çalıştığından emin olun:

```bash
ollama serve
```

### 4. Model Ayarı (İsteğe Bağlı)

Farklı bir model kullanmak istiyorsanız `config.py` dosyasında `OLLAMA_MODEL` değişkenini güncelleyin:

```python
OLLAMA_MODEL = "mistral"  # veya başka bir model
```

## ▶️ Çalıştırma

```bash
streamlit run app.py
```

Uygulama varsayılan olarak `http://localhost:8501` adresinde açılır.

## 📁 Proje Yapısı

```
Cv_Degerlendir/
├── app.py                  # Ana Streamlit uygulaması
├── config.py               # Sabitler ve konfigürasyon
├── requirements.txt        # Python bağımlılıkları
├── README.md               # Bu dosya
├── modules/
│   ├── __init__.py         # Modül paketi
│   ├── cv_parser.py        # PDF/DOCX metin ayıklama
│   ├── prompt_builder.py   # AI prompt oluşturma
│   └── ollama_client.py    # Ollama API istemcisi
└── assets/
    └── style.css           # Özel CSS stilleri
```

## 📊 Çıktı Formatı

Sistem her CV için 5 bölümlü bir analiz raporu üretir:

| Bölüm | Açıklama |
|---|---|
| 📊 Sektör Uygunluk Puanı | 100 üzerinden sayısal puan |
| 🟢 Yeşil Bayraklar | Olumlu özellikler ve güçlü noktalar |
| 🔴 Kırmızı Bayraklar | Eksiklikler, riskler, tutarsızlıklar |
| 💪 En Güçlü 3 Yön | Adayın en öne çıkan 3 özelliği |
| 👔 İK Müdürü Yorumu | Profesyonel nihai değerlendirme |

## ⚠️ Bilinen Kısıtlamalar

- **OCR desteği yoktur**: Taranmış (görüntü tabanlı) PDF'lerden metin çıkarılamaz
- **Yanıt süresi**: Dahili GPU ile 15-40 saniye arası (donanıma bağlı)
- **Dil**: Yalnızca Türkçe çıktı üretir

## 📝 Lisans

Bu proje kişisel kullanım için geliştirilmiştir.
