# -*- coding: utf-8 -*-
"""
sylgor.py — .syl kodlarini HTML5/Canvas ciktilarına donusturen
goruntuleme motoru.
Versiyon   : 2.65
Gelistirici: Mustafa SOYLU
LinkedIn   : https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/
X (Twitter): https://x.com/mustafasoylu
"""
import re
from pathlib import Path
from typing import Union


class SylgorError(Exception):
    """SylGor goruntuleme hatalari icin."""


# Temel renk paletleri
PALETLER = {
    "karanlık": {"arkaplan": "#1a1a2e", "on_plan": "#e0e0e0", "vurgu": "#0f3460", "baslik": "#e94560"},
    "aydınlık": {"arkaplan": "#ffffff", "on_plan": "#1a1a1a", "vurgu": "#2563eb", "baslik": "#1d4ed8"},
    "okyanus":  {"arkaplan": "#0a192f", "on_plan": "#ccd6f6", "vurgu": "#64ffda", "baslik": "#64ffda"},
    "orman":    {"arkaplan": "#1a2e1a", "on_plan": "#d4edda", "vurgu": "#28a745", "baslik": "#7ec850"},
}

# Desteklenen SYL gorsel komutlari
GORSEL_KOMUTLAR = {
    "BASLIK",   "YAZI",    "KUTU",   "DAIRE",
    "RENK",     "BOYUT",   "KONUM",  "PALET",
    "RESIM",    "DUGME",   "GIRIS",  "BOLUM",
}


class SylGorMotoru:
    """
    .syl kaynak kodunu HTML5 sayfasina donusturur.
    Desteklenen komutlar: BASLIK, YAZI, KUTU, DAIRE, RENK, BOYUT, PALET, BOLUM, DUGME
    """

    def __init__(self, palet: str = "karanlık", sayfa_basligi: str = "SylGor Çıktı"):
        if palet not in PALETLER:
            raise SylgorError(f"Bilinmeyen palet: {palet!r}. Mevcut: {list(PALETLER)}")
        self.palet = PALETLER[palet]
        self.palet_adi = palet
        self.sayfa_basligi = sayfa_basligi
        self._elementler = []

    def isle(self, kaynak: str) -> str:
        """SYL kaynak kodunu HTML5 stringine donusturur."""
        self._elementler = []
        for satir_no, satir in enumerate(kaynak.splitlines(), 1):
            satir = satir.strip()
            if not satir or satir.startswith("#"):
                continue
            self._satir_isle(satir, satir_no)
        return self._html_olustur()

    def dosya_isle(self, yol: Union[str, Path]) -> str:
        """Dosyadan SYL kodunu okuyup HTML5 olusturur."""
        path = Path(yol)
        if not path.is_file():
            raise SylgorError(f"Dosya bulunamadi: {yol}")
        if path.suffix.lower() != ".syl":
            raise SylgorError("Sadece .syl uzantılı dosyalar desteklenir")
        return self.isle(path.read_text(encoding="utf-8"))

    def _satir_isle(self, satir: str, no: int):
        """Tek bir satiri ayristirir."""
        m = re.match(r"^([A-ZÜĞIŞÖÇÂ_]+)\s*(.*)", satir)
        if not m:
            return
        komut, arglar = m.group(1), m.group(2).strip().strip('"').strip("'")

        if komut == "BASLIK":
            self._elementler.append({"tip": "baslik", "metin": arglar})
        elif komut == "YAZI":
            self._elementler.append({"tip": "yazi", "metin": arglar})
        elif komut == "BOLUM":
            self._elementler.append({"tip": "bolum", "metin": arglar})
        elif komut == "KUTU":
            # KUTU genislik yukseklik renk
            parcalar = arglar.split()
            w = parcalar[0] if len(parcalar) > 0 else "200"
            h = parcalar[1] if len(parcalar) > 1 else "100"
            renk = parcalar[2] if len(parcalar) > 2 else self.palet["vurgu"]
            self._elementler.append({"tip": "kutu", "w": w, "h": h, "renk": renk})
        elif komut == "DAIRE":
            r = arglar.split()[0] if arglar else "50"
            renk = arglar.split()[1] if len(arglar.split()) > 1 else self.palet["vurgu"]
            self._elementler.append({"tip": "daire", "r": r, "renk": renk})
        elif komut == "DUGME":
            self._elementler.append({"tip": "dugme", "metin": arglar})
        elif komut == "PALET":
            if arglar in PALETLER:
                self.palet = PALETLER[arglar]
        # Bilinmeyen komutlar sessizce atlanir

    def _html_olustur(self) -> str:
        p = self.palet
        elemanlar_html = ""
        for el in self._elementler:
            t = el["tip"]
            if t == "baslik":
                elemanlar_html += f'<h1 class="sg-baslik">{el["metin"]}</h1>\n'
            elif t == "bolum":
                elemanlar_html += f'<h2 class="sg-bolum">{el["metin"]}</h2>\n'
            elif t == "yazi":
                elemanlar_html += f'<p class="sg-yazi">{el["metin"]}</p>\n'
            elif t == "kutu":
                elemanlar_html += (
                    f'<div class="sg-kutu" '
                    f'style="width:{el["w"]}px;height:{el["h"]}px;'
                    f'background:{el["renk"]}"></div>\n'
                )
            elif t == "daire":
                r = el["r"]
                elemanlar_html += (
                    f'<div class="sg-daire" '
                    f'style="width:{r}px;height:{r}px;border-radius:50%;'
                    f'background:{el["renk"]}"></div>\n'
                )
            elif t == "dugme":
                elemanlar_html += f'<button class="sg-dugme">{el["metin"]}</button>\n'

        return f"""<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{self.sayfa_basligi}</title>
<style>
body{{margin:0;padding:24px;font-family:"Segoe UI",system-ui,sans-serif;
     background:{p["arkaplan"]};color:{p["on_plan"]};line-height:1.7}}
.sg-baslik{{font-size:2rem;font-weight:800;color:{p["baslik"]};margin-bottom:16px}}
.sg-bolum{{font-size:1.4rem;font-weight:700;color:{p["vurgu"]};
           border-left:4px solid {p["vurgu"]};padding-left:12px;margin:20px 0 12px}}
.sg-yazi{{margin-bottom:12px;max-width:720px}}
.sg-kutu{{border-radius:8px;margin:12px 0;display:inline-block}}
.sg-daire{{display:inline-block;margin:12px 0}}
.sg-dugme{{background:{p["vurgu"]};color:{p["arkaplan"]};border:none;
           padding:10px 22px;border-radius:8px;cursor:pointer;font-weight:600;
           font-size:1rem;transition:opacity .2s;margin:8px 0}}
.sg-dugme:hover{{opacity:.85}}
</style>
</head>
<body>
{elemanlar_html}
</body>
</html>"""

    def __repr__(self) -> str:
        return f"SylGorMotoru(palet={self.palet_adi!r})"
