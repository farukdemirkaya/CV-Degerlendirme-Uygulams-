# -*- coding: utf-8 -*-
"""
Ollama API İstemci Modülü (ollama_client.py)
=============================================
Yerel Ollama sunucusu ile HTTP üzerinden iletişim kurar.
Streaming modu destekler — tokenlar oluşturuldukça anında okunabilir.

Donanım Notu:
    Intel Iris Xe (dahili GPU) ile çalışıldığında yanıt süresi 15-40 saniye
    arasındadır. Timeout değeri 180 saniye olarak ayarlanmıştır.
"""

import json
import requests
from config import (
    OLLAMA_MODEL,
    OLLAMA_API_URL,
    OLLAMA_HEALTH_URL,
    REQUEST_TIMEOUT,
    HEALTH_CHECK_TIMEOUT,
    MODEL_OPTIONS,
)


def check_ollama_health() -> dict:
    """
    Ollama sunucusunun çalışıp çalışmadığını ve hangi modellerin
    yüklü olduğunu kontrol eder.

    Returns:
        dict: Sağlık durumu bilgisi.
            - "status": "ok" veya "error"
            - "models": Yüklü model adları listesi (başarılıysa)
            - "message": Hata mesajı (hata durumunda)
    """
    try:
        response = requests.get(OLLAMA_HEALTH_URL, timeout=HEALTH_CHECK_TIMEOUT)
        response.raise_for_status()

        data = response.json()
        # Yüklü modellerin isimlerini çıkar
        models = [model.get("name", "bilinmiyor") for model in data.get("models", [])]

        return {"status": "ok", "models": models}

    except requests.ConnectionError:
        return {
            "status": "error",
            "message": (
                "Analiz sistemine bağlanılamadı. "
                "Lütfen sistemin çalıştığından emin olun."
            ),
        }
    except requests.Timeout:
        return {
            "status": "error",
            "message": "Analiz sistemi yanıt vermedi (zaman aşımı).",
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"Beklenmeyen bir hata oluştu: {str(e)}",
        }


def generate_analysis(system_prompt: str, user_prompt: str):
    """
    Ollama API'sine streaming isteği gönderir ve yanıtı token token üretir.

    Bu fonksiyon bir Python generator'dır — her çağrıda bir sonraki
    metin parçasını (token/chunk) döndürür. Streamlit'in
    st.write_stream() ile doğrudan kullanılabilir.

    Args:
        system_prompt:  Modelin rolünü tanımlayan sistem promptu.
        user_prompt:    CV metni ve analiz talimatlarını içeren kullanıcı promptu.

    Yields:
        str: Modelin ürettiği metin parçaları (token token).

    Raises:
        ConnectionError: Ollama sunucusuna bağlanılamadığında.
        TimeoutError:    İstek zaman aşımına uğradığında.
        RuntimeError:    Diğer API hatalarında.
    """
    # API istek gövdesi
    payload = {
        "model": OLLAMA_MODEL,
        "system": system_prompt,
        "prompt": user_prompt,
        "stream": True,           # Streaming modu: token token yanıt
        "options": MODEL_OPTIONS,
    }

    try:
        # Streaming HTTP POST isteği — yanıt parça parça okunacak
        response = requests.post(
            OLLAMA_API_URL,
            json=payload,
            stream=True,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()

        # Yanıtı satır satır oku (her satır bir JSON objesi)
        for line in response.iter_lines(decode_unicode=True):
            if line:
                try:
                    chunk = json.loads(line)
                    # "response" alanında üretilen metin parçası bulunur
                    token = chunk.get("response", "")
                    if token:
                        yield token

                    # "done" alanı True ise üretim tamamlanmış demektir
                    if chunk.get("done", False):
                        break

                except json.JSONDecodeError:
                    # Bozuk JSON satırını atla, sonraki satıra geç
                    continue

    except requests.ConnectionError:
        raise ConnectionError(
            "⚠️ Analiz sistemine bağlanılamadı!\n\n"
            "Lütfen sistem yöneticinizle iletişime geçin."
        )
    except requests.Timeout:
        raise TimeoutError(
            "⏱️ İstek zaman aşımına uğradı!\n\n"
            f"Yanıt {REQUEST_TIMEOUT} saniye içinde alınamadı. "
            "Bu durum çok uzun CV'lerde veya sistem yükü altında oluşabilir. "
            "Lütfen tekrar deneyin."
        )
    except requests.HTTPError as e:
        status_code = e.response.status_code if e.response else "bilinmiyor"

        if status_code == 404:
            raise RuntimeError(
                "🔍 Analiz modeli bulunamadı.\n\n"
                "Lütfen sistem yapılandırmasını kontrol edin."
            )
        else:
            raise RuntimeError(
                f"❌ Analiz hatası (HTTP {status_code}). Lütfen tekrar deneyin."
            )
