# -*- coding: utf-8 -*-
"""
CV Ayrıştırma Modülü (cv_parser.py)
====================================
PDF ve DOCX formatındaki CV dosyalarından metin çıkarma işlemlerini
gerçekleştirir. OCR kullanılmaz — yalnızca dijital metin katmanı okunur.

Desteklenen formatlar:
    - PDF  → pdfplumber kütüphanesi ile
    - DOCX → python-docx kütüphanesi ile
"""

import io
import pdfplumber
from docx import Document


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    PDF dosyasından metin ayıklar.

    Her sayfa sırayla okunur ve boş sayfalar atlanır.
    Taranmış (görüntü tabanlı) PDF'lerde metin çıkarılamaz;
    bu durumda boş string döner.

    Args:
        file_bytes: PDF dosyasının byte verisi.

    Returns:
        Ayıklanan metnin tamamı (sayfalar arası çift yeni satır ile ayrılır).
    """
    text_parts = []

    # pdfplumber byte akışı (BytesIO) üzerinden çalışabilir
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text()

            if page_text and page_text.strip():
                text_parts.append(page_text.strip())
            # Boş sayfa → atla (taranmış görüntü olabilir)

    return "\n\n".join(text_parts)


def extract_text_from_docx(file_bytes: bytes) -> str:
    """
    DOCX (Word) dosyasından metin ayıklar.

    Hem paragraflar hem de tablolar okunur. Tablolardaki hücreler
    sekme karakteri ile ayrılır, satırlar yeni satır ile ayrılır.

    Args:
        file_bytes: DOCX dosyasının byte verisi.

    Returns:
        Ayıklanan metnin tamamı.
    """
    doc = Document(io.BytesIO(file_bytes))
    text_parts = []

    # ── Paragrafları oku ──
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text_parts.append(paragraph.text.strip())

    # ── Tabloları oku ──
    # CV'lerde bilgiler sıklıkla tablo formatında sunulur
    for table in doc.tables:
        for row in table.rows:
            row_text = "\t".join(
                cell.text.strip() for cell in row.cells if cell.text.strip()
            )
            if row_text:
                text_parts.append(row_text)

    return "\n".join(text_parts)


def parse_cv(uploaded_file) -> str:
    """
    Yüklenen CV dosyasını ayrıştırarak metin içeriğini döndürür.

    Dosya uzantısına göre uygun ayıklama fonksiyonunu çağırır.
    Desteklenmeyen format veya okuma hatası durumunda açıklayıcı
    hata mesajı fırlatır.

    Args:
        uploaded_file: Streamlit'in st.file_uploader() tarafından
                       döndürdüğü UploadedFile nesnesi.

    Returns:
        CV'den ayıklanan ham metin.

    Raises:
        ValueError: Desteklenmeyen dosya formatı veya boş/okunamayan dosya.
    """
    # Dosya adından uzantıyı al
    file_name = uploaded_file.name.lower()

    # Dosya pointer'ını başa sar (önceki okumalardan kalmış olabilir)
    uploaded_file.seek(0)
    file_bytes = uploaded_file.read()

    # Dosya boyutu kontrolü (boş dosya)
    if not file_bytes or len(file_bytes) == 0:
        raise ValueError("Yüklenen dosya boş. Lütfen geçerli bir CV dosyası yükleyin.")

    # Uzantıya göre uygun ayrıştırıcıyı çağır
    try:
        if file_name.endswith(".pdf"):
            text = extract_text_from_pdf(file_bytes)
        elif file_name.endswith(".docx"):
            text = extract_text_from_docx(file_bytes)
        else:
            raise ValueError(
                f"Desteklenmeyen dosya formatı: '{file_name}'. "
                "Yalnızca .pdf ve .docx dosyaları desteklenmektedir."
            )
    except ValueError:
        # ValueError'ları olduğu gibi yeniden fırlat
        raise
    except Exception as e:
        raise ValueError(
            f"Dosya okunurken bir hata oluştu: {str(e)}. "
            "Dosya bozuk veya şifreli olabilir. "
            "Lütfen farklı bir dosya deneyin."
        )

    # Ayıklanan metin kontrolü
    if not text or not text.strip():
        raise ValueError(
            "CV dosyasından metin ayıklanamadı. "
            "Bu durum genellikle taranmış (görüntü tabanlı) PDF'lerde oluşur. "
            "Lütfen metin katmanı içeren bir PDF veya Word dosyası yükleyin."
        )

    return text.strip()
