<h1 align="center">📄 CV Değerlendirme Sistemi</h1>

<p align="center">
  <b>CV'leri deneyimli bir İK Müdürü gözüyle puanlayan, tamamen yerel çalışan yapay zekâ destekli analiz aracı.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=2b3137" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/UI-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white&labelColor=2b3137" alt="Streamlit">
  <img src="https://img.shields.io/badge/LLM-Ollama_(Llama_3)-000000?style=for-the-badge&logo=ollama&logoColor=white&labelColor=2b3137" alt="Ollama">
  <img src="https://img.shields.io/badge/Gizlilik-%C4%B0nternetsiz_%2F_Yerel-2EA043?style=for-the-badge&logo=lock&logoColor=white&labelColor=2b3137" alt="Yerel">
</p>

<p align="center">
  <img src="docs/images/01-ana-ekran.jpg" alt="Ana ekran" width="800">
  <br>
  <sub>Sol panelden CV yüklenir, sektör seçilir ve analiz başlatılır.</sub>
</p>

---

## Bu proje ne yapar?

Bir iş ilanına yüzlerce CV gelir. Her birini okumak, sektöre uygun mu diye tartmak ve kimin mülakata çağrılacağına karar vermek saatler sürer.

**CV Değerlendirme Sistemi** bir CV'yi (PDF veya Word) okur ve seçilen sektöre göre 20 yıllık deneyimli, dobra bir İK Müdürü gibi değerlendirir:

- **100 üzerinden sektör uygunluk puanı** ve uyum etiketi verir.
- **Yeşil bayrakları** (güçlü yönler) ve **kırmızı bayrakları** (eksikler, riskler, tutarsızlıklar) listeler.
- **En güçlü 3 yönü** çıkarır.
- **İK Müdürü yorumu** yazar: "Bu adayı mülakata çağırır mıyım, neden?"

> 🔒 **Verileriniz bilgisayarınızdan çıkmaz.** Analiz, bilgisayarınızda çalışan [Ollama](https://ollama.com/) üzerindeki yerel bir dil modeliyle yapılır. CV hiçbir buluta ya da harici API'ye gönderilmez.

---

## Özellikler

| Özellik | Açıklama |
|---|---|
| 📎 **PDF & Word desteği** | `.pdf` (pdfplumber) ve `.docx` (python-docx) dosyaları okunur. Word'deki tablolar da metne dahil edilir. |
| 🏭 **15 sektör** | Bilişim, Finans, Sağlık, Eğitim, Hukuk, İnşaat, Pazarlama, İK, Lojistik, Enerji, Turizm, Medya, Perakende, Üretim, Tarım. |
| 📋 **İşveren kriterleri** | "3 yıl Python, İngilizce B2" gibi özel kriterler yazılırsa değerlendirmede ağırlıklı olarak dikkate alınır. |
| 🤖 **Yerel yapay zekâ** | Ollama + Llama 3 (ya da Mistral, Gemma vb.). İnternet gerekmez. |
| ⚡ **Canlı akış** | Model yanıtı token token akar. İlerleme durum kutusunda görünür. |
| 📊 **Puan kartı** | Rapordaki puan otomatik okunur ve renkli bir uyum etiketiyle gösterilir. |
| 🩺 **Sağlık kontrolü** | Açılışta Ollama'nın çalışıp çalışmadığı ve modelin yüklü olup olmadığı kontrol edilir. |
| 🌙 **Koyu tema** | Lacivert, göz yormayan özel Streamlit teması. |

---

## Ekran Görüntüleri

### 🏠 Ana Ekran
<p align="center"><img src="docs/images/01-ana-ekran.jpg" alt="Ana ekran" width="800"></p>

Uygulama açıldığında Ollama bağlantısı kontrol edilir. Her şey yolundaysa **"Sistem hazır — Analiz başlatılabilir."** mesajı çıkar. Ortada 4 adımlık kullanım rehberi bulunur.

### ⚙️ Analiz Ayarları (Sol Panel)

<table>
  <tr>
    <td align="center" width="33%"><img src="docs/images/02-sektor-secimi.jpg" alt="Sektör seçimi" width="250"><br><sub><b>Sektör Seçimi</b></sub></td>
    <td align="center" width="33%"><img src="docs/images/03-isveren-kriterleri.jpg" alt="İşveren kriterleri" width="250"><br><sub><b>İşveren Kriterleri</b></sub></td>
    <td align="center" width="33%"><img src="docs/images/04-yan-panel.jpg" alt="Yan panel" width="220"><br><sub><b>Analizi Başlat</b></sub></td>
  </tr>
</table>

1. **CV Dosyası:** PDF veya Word dosyası yüklenir (en fazla 10 MB).
2. **Sektör Seçimi:** Adayın başvurduğu sektör 15 seçenekten seçilir.
3. **İşveren Kriterleri** *(isteğe bağlı)*: Aranan nitelikler serbest metin olarak yazılır. Örnek: `Software Developer, C#, .NET & SQL Server`.
4. **Analizi Başlat:** CV ve sektör seçilmeden buton pasif kalır, neyin eksik olduğu altında yazar.

### ⏳ Analiz Ediliyor
<p align="center"><img src="docs/images/05-analiz-ediliyor.jpg" alt="Analiz ediliyor" width="800"></p>

CV metni ayıklanır ve kelime sayısı gösterilir. Ardından model İK değerlendirmesini hazırlar. Bu işlem donanıma göre **15–60 saniye** sürer.

### 📊 Sektör Uygunluk Puanı
<p align="center"><img src="docs/images/06-uygunluk-puani.jpg" alt="Uygunluk puanı" width="800"></p>

Puan rapordan otomatik okunur ve etiketlenir:

| Puan | Etiket |
|---|---|
| 81 – 100 | 🟢 Mükemmel Uyum |
| 71 – 80 | 🟢 İyi Uyum |
| 41 – 70 | 🟡 Orta Uyum |
| 0 – 40 | 🔴 Düşük Uyum |

### 📝 Analiz Çıktısı
<p align="center"><img src="docs/images/07-analiz-ciktisi.jpg" alt="Analiz çıktısı" width="800"></p>

Rapor her zaman aynı 5 bölümden oluşur:

| Bölüm | İçerik |
|---|---|
| 📊 **Sektör Uygunluk Puanı** | 100 üzerinden puan ve kısa gerekçesi. |
| 🟢 **Yeşil Bayraklar** | Adayın somut güçlü yönleri. |
| 🔴 **Kırmızı Bayraklar** | Eksikler, kariyer boşlukları, tutarsızlıklar, abartılı ifadeler. |
| 💪 **En Güçlü 3 Yön** | Adayı öne çıkaran üç özellik. |
| 👔 **İK Müdürü Yorumu** | Mülakata çağrılır mı, neden? 3–5 cümlelik samimi değerlendirme. |

### 👔 İK Müdürü Yorumu
<p align="center"><img src="docs/images/08-ik-yorumu.jpg" alt="İK müdürü yorumu" width="800"></p>

Sonda modelin nihai kararı yer alır. **Ayıklanan CV Metni (Ham Veri)** bölümü açılarak modelin CV'den tam olarak neyi okuduğu kontrol edilebilir.

---

## Nasıl Çalışır?

```mermaid
flowchart LR
    A[CV yükle<br>PDF / DOCX] --> B[cv_parser.py<br>metni ayıkla]
    S[Sektör +<br>işveren kriterleri] --> C
    B --> C[prompt_builder.py<br>İK Müdürü promptu]
    C --> D[ollama_client.py<br>yerel API, streaming]
    D --> E[(Ollama<br>Llama 3)]
    E --> F[app.py<br>puan kartı + 5 bölümlü rapor]
```

1. **`cv_parser.py`**: Dosyadaki metin katmanını okur. Boş ya da taranmış PDF'lerde anlaşılır bir hata verir.
2. **`prompt_builder.py`**: Modele iki prompt hazırlar:
   - **Sistem promptu:** Modeli dobra, klişe cümle kurmayan, puan şişirmeyen bir İK Müdürü rolüne sokar ve 5 bölümlü zorunlu çıktı formatını tanımlar.
   - **Kullanıcı promptu:** CV metnini, seçilen sektörü ve işveren kriterlerini ekler.
3. **`ollama_client.py`**: `http://localhost:11434/api/generate` adresine streaming istek atar ve yanıtı parça parça döndürür.
4. **`app.py`**: Yanıtı toplar, puanı ayıklar, puan kartını ve raporu gösterir. Son analiz oturum boyunca saklanır.

### Model ayarları

[`config.py`](config.py) içinde değiştirilebilir:

| Ayar | Varsayılan | Açıklama |
|---|---|---|
| `OLLAMA_MODEL` | `llama3` | Kullanılacak model (`mistral`, `gemma2` vb.). |
| `temperature` | `0.7` | Yorumların çeşitliliği. |
| `num_predict` | `2048` | En fazla üretilecek token. |
| `REQUEST_TIMEOUT` | `180` sn | Yavaş donanımlar (dahili GPU) için zaman aşımı. |
| `MAX_FILE_SIZE_MB` | `10` | En büyük CV dosyası. |
| `SECTORS` | 15 sektör | Listeye ekleme yaparak yeni sektör eklenebilir. |

---

## Kurulum

### Gereksinimler

- Python 3.9 veya üstü
- [Ollama](https://ollama.com/download)
- En az bir yerel model (önerilen: `llama3`)

### Adımlar

**1. Projeyi indir**

```bash
git clone https://github.com/farukdemirkaya/CV-Degerlendirme-Uygulams-.git
cd CV-Degerlendirme-Uygulams-
```

**2. (Önerilen) Sanal ortam oluştur**

```bash
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux
```

**3. Bağımlılıkları yükle**

```bash
pip install -r requirements.txt
```

**4. Ollama modelini indir**

```bash
ollama pull llama3
```

**5. Çalıştır**

Windows'ta en kolay yol **`BASLAT.bat`** dosyasına çift tıklamaktır. Betik önce Ollama'nın çalıştığını kontrol eder, sonra uygulamayı başlatır.

Ya da elle başlatın:

```bash
streamlit run app.py
```

Tarayıcıda **http://localhost:8501** adresini açın.

> 💡 "Analiz sistemi şu anda kullanılamıyor" uyarısı görürseniz Ollama çalışmıyordur. Başlat menüsünden Ollama'yı açın ya da `ollama serve` komutunu çalıştırın.

---

## Proje Yapısı

```
CV-Degerlendirme-Uygulams-/
├── app.py                  # Streamlit arayüzü: yan panel, puan kartı, rapor
├── config.py               # Model, zaman aşımı, sektör listesi ve diğer ayarlar
├── requirements.txt        # Python bağımlılıkları
├── BASLAT.bat              # Windows için tek tıkla başlatma
├── .streamlit/
│   └── config.toml         # Koyu tema ve sunucu ayarları
├── assets/
│   └── style.css           # Özel CSS
├── modules/
│   ├── cv_parser.py        # PDF / DOCX metin ayıklama
│   ├── prompt_builder.py   # İK Müdürü sistem ve kullanıcı promptları
│   └── ollama_client.py    # Ollama sağlık kontrolü ve streaming istemcisi
└── docs/images/            # README ekran görüntüleri
```

---

## Bilinen Kısıtlamalar

- **OCR yok:** Taranmış (görüntü tabanlı) PDF'lerden metin çıkarılamaz. Metin katmanı olan bir PDF ya da Word dosyası kullanın.
- **Yanıt süresi:** Dahili GPU ile 15–60 saniye, donanıma bağlı.
- **Dil:** Çıktı yalnızca Türkçedir.
- **Yapay zekâ yorumudur:** Sonuçlar karar desteği içindir. Nihai işe alım kararı insan değerlendirmesiyle verilmelidir.

---

## Teknolojiler

| Katman | Teknoloji |
|---|---|
| Dil | Python 3 |
| Arayüz | Streamlit |
| Yapay zekâ | Ollama (Llama 3 / Mistral) |
| PDF okuma | pdfplumber |
| Word okuma | python-docx |
| HTTP | requests (streaming) |

---

<p align="center">
  <sub>Geliştiren: <a href="https://github.com/farukdemirkaya">Ömer Faruk Demirkaya</a> · Beğendiyseniz ⭐ vermeyi unutmayın!</sub>
</p>
