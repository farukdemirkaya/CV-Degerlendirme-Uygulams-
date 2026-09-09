# -*- coding: utf-8 -*-
"""
CV Değerlendirme Sistemi — Modüller Paketi
==========================================
Bu paket, CV ayrıştırma, prompt oluşturma ve Ollama API
iletişimi modüllerini içerir.
"""

from .cv_parser import parse_cv
from .prompt_builder import build_prompts
from .ollama_client import generate_analysis, check_ollama_health
