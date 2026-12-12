# SylGor — .syl to HTML5 Renderer

> Convert .syl source files directly to HTML5 pages with Turkish visual commands

[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://python.org)
[![SYL](https://img.shields.io/badge/language-SYL-cyan.svg)](https://github.com/mustafa-soylu-full-stack-developer/syl)
[![Live](https://img.shields.io/badge/live-GitHub%20Pages-green.svg)](https://mustafa-soylu-full-stack-developer.github.io/sylgor/)

**[Canli Site / Live Site](https://mustafa-soylu-full-stack-developer.github.io/sylgor/)** — [GitHub](https://github.com/mustafa-soylu-full-stack-developer/sylgor) — [Issues](https://github.com/mustafa-soylu-full-stack-developer/sylgor/issues)

---

## Turkce

SylGor, Turkce gorsel komutlarla yazilmis .syl dosyalarini dogrudan HTML5 sayfasina donusturur. 40+ komut destegi: BASLIK, YAZI, KART, TABLO, DUGME, PAYLAS, PWA_YUKLE. Cok dil, nav, bilesenler, genisletilebilir.

### Ozellikler

- 40+ Turkce gorsel komut
- Cok sayfa (multi-page) destegi
- Otomatik nav, footer, dil secici
- KART, OZELLIK, STAT grid bilesenleri
- PWA, paylasim, dil sistemi dahil
- register_komut() ile ozel komut ekleme

### Kurulum

```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/sylgor.git
cd sylgor

# .syl dosyasindan HTML uret:
from sylgor_engine import SylGorMotoru
motor = SylGorMotoru()
html = motor.isle_string_tam(open("pages/anasayfa.syl").read())
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

# Toplu build:
python sylgor_build.py
```

---

## English

SylGor converts .syl files written with Turkish visual commands directly to HTML5 pages. 40+ command support: BASLIK, YAZI, KART, TABLO, DUGME, PAYLAS, PWA_YUKLE. Multi-language, nav, components, extensible.

### Features

- 40+ Turkish visual commands
- Multi-page support
- Automatic nav, footer, language selector
- KART, OZELLIK, STAT grid components
- PWA, sharing, language system included
- Extensible via register_komut()

---

## SYL Ekosistemi

Bu proje SYL programlama dili ekosistemi ile geliştirilmiştir.

| Modül | Aciklama |
|-------|----------|
| [SYL](https://github.com/mustafa-soylu-full-stack-developer/syl) | Iki dilli programlama dili (TR/EN) |
| [SylSir v2](https://github.com/mustafa-soylu-full-stack-developer/sylsir) | RSA-4096 + AES-256-GCM sifreleme |
| [SylDamga v2](https://github.com/mustafa-soylu-full-stack-developer/syldamga) | QR kod, steganografi, Orhun |
| [SylAmbar](https://github.com/mustafa-soylu-full-stack-developer/sylambar) | JSON belge veritabani |
| [SylOz](https://github.com/mustafa-soylu-full-stack-developer/syloz) | SHA-256/512/BLAKE2b ozet motoru |
| [SylGor](https://github.com/mustafa-soylu-full-stack-developer/sylgor) | .syl → HTML5 donusturucu |

---

## PWA — Cihazina Yukle / Install on Device

| Platform | Steps |
|----------|-------|
| Android | Chrome → menu → Add to Home Screen |
| iPhone/iPad | Safari → Share → Add to Home Screen |
| Windows/Mac | Chrome/Edge → address bar icon → Install |

Internetsiz calisir · Reklam yok · Veri toplanmaz · MIT lisansi

---

## Katki / Contributing

- [Oneri Gonder / Suggest an improvement](https://github.com/mustafa-soylu-full-stack-developer/sylgor/issues/new?template=suggestion.md)
- [Hata Bildir / Report a bug](https://github.com/mustafa-soylu-full-stack-developer/sylgor/issues/new?template=bug_report.md)
- Pull Request: `main` branch'ine gonderin, CI gecmeli

---

## Iletisim / Contact

[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black.svg?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5.svg?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)
[![X](https://img.shields.io/badge/X-mustafasoylu-black.svg?logo=x)](https://x.com/mustafasoylu)

---

<sub>Mustafa SOYLU tarafindan insanlik adina ucretsiz gelistirilmistir. / Developed free of charge by Mustafa SOYLU for the benefit of everyone.</sub>
