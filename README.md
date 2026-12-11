# 🎨 SylGor — .syl → HTML5 Görüntüleme Motoru

[![License](https://img.shields.io/badge/license-MIT-green)](#{})
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](#{})

> **[🌐 Canlı Site](https://mustafa-soylu-full-stack-developer.github.io/sylgor/)** · [GitHub](https://github.com/mustafa-soylu-full-stack-developer/sylgor)

## Türkçe

SylGor, `.syl` kaynak kodlarını doğrudan HTML5 sayfasına dönüştüren görüntüleme motorudur.
`BASLIK`, `YAZI`, `KUTU`, `DAIRE`, `DUGME` gibi Türkçe görsel komutlarla profesyonel sayfalar oluşturun.

### Desteklenen Komutlar
| Komut | Açıklama |
|-------|----------|
| `BASLIK "metin"` | Büyük başlık |
| `BOLUM "metin"` | Bölüm başlığı |
| `YAZI "metin"` | Paragraf metni |
| `KUTU 200 100 #renk` | Renkli dikdörtgen |
| `DAIRE 60 #renk` | Daire |
| `DUGME "etiket"` | Tıklanabilir buton |
| `PALET karanlık\|aydınlık\|okyanus\|orman` | Renk paleti |

### Kullanım
```python
from sylgor import SylGorMotoru
sg = SylGorMotoru(palet="karanlık")
html = sg.isle("""
BASLIK "Merhaba SylGor"
YAZI "Bu bir SYL görüntüleme örneğidir."
KUTU 300 80 #0ea5e9
DUGME "Devam Et"
""")
with open("cikti.html", "w", encoding="utf-8") as f:
    f.write(html)
```

## English
SylGor converts `.syl` source code directly to HTML5 pages using Turkish visual commands.

---
[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)

<sub>Mustafa SOYLU tarafından insanlık adına ücretsiz geliştirilmiştir.</sub>
