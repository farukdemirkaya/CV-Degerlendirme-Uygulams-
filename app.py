# -*- coding: utf-8 -*-
"""
CV Değerlendirme Sistemi — Ana Uygulama (app.py) v1.3
======================================================
React DOM çakışmasını tamamen ortadan kaldıran sürüm.

Yaklaşım:
  - unsafe_allow_html SADECE <style> CSS enjeksiyonunda
  - Tüm içerik Streamlit-native bileşenlerle
  - Streaming: st.status() içinde güvenli metin toplama
  - Hiç placeholder.empty() veya DOM manipülasyonu yok
"""

import re
import sys
import os
import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    APP_TITLE,
    APP_DESCRIPTION,
    APP_VERSION,
    SECTORS,
    SUPPORTED_FILE_TYPES,
    MAX_FILE_SIZE_MB,
    OLLAMA_MODEL,
)
from modules.cv_parser import parse_cv
from modules.prompt_builder import build_prompts
from modules.ollama_client import generate_analysis, check_ollama_health


# ─────────────────────────────────────────────
# Sayfa Konfigürasyonu
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="CV Değerlendirme Sistemi",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ─────────────────────────────────────────────
# CSS Yükleme (tek seferlik, statik)
# ─────────────────────────────────────────────
css_path = os.path.join(os.path.dirname(__file__), "assets", "style.css")
if os.path.exists(css_path):
    with open(css_path, "r", encoding="utf-8") as _f:
        st.markdown(f"<style>{_f.read()}</style>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# Session State
# ─────────────────────────────────────────────
if "result" not in st.session_state:
    st.session_state.result = None
if "result_cv" not in st.session_state:
    st.session_state.result_cv = None
if "result_sector" not in st.session_state:
    st.session_state.result_sector = None
if "cv_raw_text" not in st.session_state:
    st.session_state.cv_raw_text = None


# ─────────────────────────────────────────────
# Yardımcı Fonksiyonlar
# ─────────────────────────────────────────────
def extract_score(text):
    """Model çıktısından puanı ayıklar."""
    if not text:
        return None
    for pattern in [r"(\d{1,3})\s*/\s*100", r"(\d{1,3})\s+üzerinden"]:
        m = re.search(pattern, text)
        if m:
            s = int(m.group(1))
            if 0 <= s <= 100:
                return s
    return None


def score_label(s):
    if s >= 81: return "Mükemmel Uyum"
    if s >= 71: return "İyi Uyum"
    if s >= 41: return "Orta Uyum"
    return "Düşük Uyum"


def split_sections(text):
    """AI çıktısını 5 bölüme ayırır."""
    out = {"score": "", "green": "", "red": "", "strong": "", "hr": ""}
    if not text:
        return out

    keys = [("📊", "score"), ("🟢", "green"), ("🔴", "red"),
            ("💪", "strong"), ("👔", "hr")]

    pos = []
    for emoji, key in keys:
        i = text.find(emoji)
        if i != -1:
            pos.append((i, key))
    pos.sort()

    for idx, (p, k) in enumerate(pos):
        end = pos[idx + 1][0] if idx + 1 < len(pos) else len(text)
        chunk = text[p:end].strip()
        lines = chunk.split("\n", 1)
        out[k] = lines[1].strip() if len(lines) > 1 else ""

    return out


def show_results(response_text):
    """Yapılandırılmış sonuçları Streamlit-native bileşenlerle gösterir."""

    # ── Puan ──
    score = extract_score(response_text)
    if score is not None:
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            st.metric("Sektör Uygunluk Puanı", f"{score} / 100", score_label(score))

    st.divider()

    sec = split_sections(response_text)

    # ── Yeşil Bayraklar ──
    if sec["green"]:
        st.subheader("🟢 Yeşil Bayraklar")
        st.markdown(sec["green"])
        st.divider()

    # ── Kırmızı Bayraklar ──
    if sec["red"]:
        st.subheader("🔴 Kırmızı Bayraklar")
        st.markdown(sec["red"])
        st.divider()

    # ── En Güçlü 3 Yön ──
    if sec["strong"]:
        st.subheader("💪 En Güçlü 3 Yön")
        st.markdown(sec["strong"])
        st.divider()

    # ── İK Müdürü Yorumu ──
    if sec["hr"]:
        st.subheader("👔 İK Müdürü Yorumu")
        st.markdown(sec["hr"])
        st.divider()

    # Eğer hiç bölüm ayrıştırılamadıysa ham çıktıyı göster
    if not any([sec["green"], sec["red"], sec["strong"], sec["hr"]]):
        st.subheader("📝 Analiz Çıktısı")
        st.markdown(response_text)


# ─────────────────────────────────────────────
# Başlık
# ─────────────────────────────────────────────
st.title(APP_TITLE)
st.caption(f"{APP_DESCRIPTION} • v{APP_VERSION}")


# ─────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Analiz Ayarları")
    st.divider()

    # 1. CV Yükleme
    st.subheader("📎 CV Dosyası")
    uploaded_file = st.file_uploader(
        "PDF veya Word dosyası yükleyin",
        type=SUPPORTED_FILE_TYPES,
        help=f"Desteklenen: .pdf, .docx — Maks: {MAX_FILE_SIZE_MB} MB",
    )

    file_ok = False
    if uploaded_file:
        fsize = len(uploaded_file.getvalue()) / (1024 * 1024)
        if fsize > MAX_FILE_SIZE_MB:
            st.error(f"❌ Dosya çok büyük: {fsize:.1f} MB")
        else:
            st.success(f"✅ {uploaded_file.name} ({fsize:.1f} MB)")
            file_ok = True

    st.divider()

    # 2. Sektör
    st.subheader("🏭 Sektör Seçimi")
    selected_sector = st.selectbox(
        "Adayın başvurduğu sektörü seçin",
        options=["— Sektör Seçin —"] + SECTORS,
    )
    sector_ok = selected_sector != "— Sektör Seçin —"

    st.divider()

    # 3. Kriterler
    st.subheader("📋 İşveren Kriterleri")
    employer_criteria = st.text_area(
        "Özel kriterlerinizi girin (isteğe bağlı)",
        placeholder="Örn: 3 yıl Python, takım liderliği, İngilizce B2...",
        height=100,
    )

    st.divider()

    # 4. Buton
    can_analyze = file_ok and sector_ok
    analyze_btn = st.button(
        "🔍 Analizi Başlat",
        use_container_width=True,
        disabled=not can_analyze,
    )

    if not can_analyze and not analyze_btn:
        missing = []
        if not uploaded_file:
            missing.append("CV dosyası yükleyin")
        elif not file_ok:
            missing.append("Geçerli boyutta dosya yükleyin")
        if not sector_ok:
            missing.append("Sektör seçin")
        if missing:
            st.info("ℹ️ " + " ve ".join(missing))

    st.divider()
    st.caption(
        "🔒 Verileriniz güvende  \n"
        "📊 Profesyonel İK analizi"
    )


# ─────────────────────────────────────────────
# Ollama Durum Kontrolü
# ─────────────────────────────────────────────
health = check_ollama_health()

if health["status"] == "ok":
    models = health.get("models", [])
    if models:
        st.success("✅ Sistem hazır — Analiz başlatılabilir.")
        model_bases = [m.split(":")[0] for m in models]
        if OLLAMA_MODEL.split(":")[0] not in model_bases:
            st.warning("⚠️ Sistem yapılandırması eksik. Lütfen yöneticiyle iletişime geçin.")
    else:
        st.warning("⚠️ Sistem yapılandırması eksik. Lütfen yöneticiyle iletişime geçin.")
else:
    st.error("❌ Analiz sistemi şu anda kullanılamıyor. Lütfen daha sonra tekrar deneyin.")


# ─────────────────────────────────────────────
# Ana İçerik
# ─────────────────────────────────────────────
if analyze_btn and can_analyze:

    # Ollama kontrolü
    if health["status"] != "ok":
        st.error("❌ Analiz sistemi şu anda kullanılamıyor. Lütfen daha sonra tekrar deneyin.")
        st.stop()

    # ── CV Oku ──
    try:
        uploaded_file.seek(0)
        cv_text = parse_cv(uploaded_file)
    except ValueError as e:
        st.error(f"⚠️ {e}")
        st.stop()
    except Exception as e:
        st.error(f"❌ CV okunamadı: {e}")
        st.stop()

    wc = len(cv_text.split())
    if wc < 10:
        st.warning("⚠️ CV'den çok az metin çıktı. Taranmış PDF olabilir.")
    else:
        st.success(f"✅ CV okundu — **{wc} kelime**")

    # ── Prompt ──
    sys_p, usr_p = build_prompts(cv_text, selected_sector, employer_criteria)

    # ── AI Analizi — st.status() ile güvenli streaming ──
    # st.status() kendi DOM ağacı oluşturur, dışarıyla çakışmaz
    full_response = ""

    with st.status(
        "🔍 CV analiz ediliyor... (15-60 sn)",
        expanded=True,
    ) as status:
        st.write("İK değerlendirmesi hazırlanıyor, lütfen bekleyin...")

        try:
            # Token'ları topla — status içinde güvenle güncelle
            text_area = st.empty()
            collected = ""

            for token in generate_analysis(sys_p, usr_p):
                collected += token
                # Status içindeki text_area'yı güncelle
                text_area.text(collected)

            full_response = collected
            status.update(label="✅ Analiz tamamlandı!", state="complete", expanded=False)

        except ConnectionError as e:
            status.update(label="❌ Bağlantı hatası", state="error")
            st.error(str(e))
            st.stop()
        except TimeoutError as e:
            status.update(label="❌ Zaman aşımı", state="error")
            st.error(str(e))
            st.stop()
        except RuntimeError as e:
            status.update(label="❌ Model hatası", state="error")
            st.error(str(e))
            st.stop()
        except Exception as e:
            status.update(label="❌ Hata", state="error")
            st.error(f"Beklenmeyen hata: {e}")
            st.stop()

    # Sonuçları kaydet
    if full_response:
        st.session_state.result = full_response
        st.session_state.result_cv = uploaded_file.name
        st.session_state.result_sector = selected_sector
        st.session_state.cv_raw_text = cv_text

        # Yapılandırılmış sonuçları göster
        show_results(full_response)

        with st.expander("📝 Ayıklanan CV Metni (Ham Veri)"):
            st.text(cv_text)

elif st.session_state.result:
    # ── Önceki sonuç ──
    st.caption(
        f"📌 Son analiz: **{st.session_state.result_cv}** "
        f"— {st.session_state.result_sector}"
    )
    show_results(st.session_state.result)

    if st.session_state.cv_raw_text:
        with st.expander("📝 Ayıklanan CV Metni (Ham Veri)"):
            st.text(st.session_state.cv_raw_text)

else:
    # ── Hoş Geldiniz ──
    st.header("🚀 Nasıl Kullanılır?")
    st.markdown("""
1. **CV Yükleyin** — Sol panelden PDF veya Word dosyası seçin
2. **Sektör Belirleyin** — Adayın başvurduğu sektörü seçin
3. **Kriter Ekleyin** — (İsteğe bağlı) İşverenin aradığı nitelikleri yazın
4. **Analizi Başlatın** — Butona tıklayın ve sonuçları bekleyin

> 💡 *CV'niz deneyimli bir İK Müdürü perspektifinden analiz edilir. Tüm verileriniz güvende kalır.*
""")

# ─────────────────────────────────────────────
# Footer — Geliştirici Bilgisi
# ─────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #5a6e82; font-size: 0.85rem; padding: 1rem 0;'>"
    "Geliştiren: <strong>Ömer Faruk Demirkaya</strong>"
    "</div>",
    unsafe_allow_html=True,
)
