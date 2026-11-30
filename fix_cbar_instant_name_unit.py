from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

START = "<!-- EW_CBAR_INSTANT_NAME_UNIT_START -->"
END = "<!-- EW_CBAR_INSTANT_NAME_UNIT_END -->"

if START in html and END in html:
    html = html[:html.index(START)] + html[html.index(END) + len(END):]

patch = """<!-- EW_CBAR_INSTANT_NAME_UNIT_START -->
<script>
(function () {
  if (window.__ewCbarInstantNameUnit) return;
  window.__ewCbarInstantNameUnit = true;

  const UNIT_MAP = [
    { re: /r[üu]zgar|wind|hamle|gust/i, unit: "km/s" },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg]mur|sa[ğg]anak|buharla[şs]ma|terleme|\\btp\\b|rain|showers|et0/i, unit: "mm" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, unit: "cm" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, unit: "m" },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, unit: "hPa" },
    { re: /nem|bulut|humidity|cloud/i, unit: "%" },
    { re: /radyasyon|radiation|solar/i, unit: "W/m²" },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|toprak|temperature/i, unit: "°C" }
  ];

  let selectedVar = {
    name: "",
    unit: ""
  };

  function inferUnit(name, rawUnit) {
    const u = (rawUnit || "").trim();
    if (u && !/^(Birim|Unit|—|-)$/i.test(u)) return u;
    for (const item of UNIT_MAP) {
      if (item.re.test(name)) return item.unit;
    }
    return "°C";
  }

  function parseCandidateFromElement(el) {
    if (!el) return null;
    const itemEl = el.closest ? (el.closest(".ew-ep-item, [data-var], [data-code], button, li") || el) : el;
    const spans = itemEl.querySelectorAll ? itemEl.querySelectorAll("span") : [];
    let name = "";
    let rawUnit = "";

    if (spans.length >= 2) {
      name = (spans[0].textContent || "").replace(/\\s+/g, " ").trim();
      rawUnit = (spans[1].textContent || "").replace(/\\s+/g, " ").trim();
    } else {
      const full = (itemEl.textContent || "").replace(/\\s+/g, " ").trim();
      const unitMatch = full.match(/^(.*?)\\s+(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²)$/i);
      if (unitMatch) {
        name = unitMatch[1].trim();
        rawUnit = unitMatch[2].trim();
      } else {
        name = full;
      }
    }

    if (!name || name.length < 2 || name.length > 90) return null;
    if (/^(ECMWF DEĞİŞKENLER|Türkçe veya kod ara|Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\)|GİRİŞ|ÇIKIŞ|OYNAT|DURDUR|ANLIK|Konum|KOORDİNAT)$/i.test(name)) {
      return null;
    }

    return {
      name,
      unit: inferUnit(name, rawUnit)
    };
  }

  function writeCbarNameAndUnit() {
    if (!selectedVar.name) return;
    const cbar =
      document.getElementById("ew-exact-cbar-box") ||
      document.getElementById("ew-restored-cbar") ||
      document.getElementById("ew-cbar");
    if (!cbar) return;

    const targetText = `${selectedVar.name} · Birim: ${selectedVar.unit}`;
    const walker = document.createTreeWalker(cbar, NodeFilter.SHOW_TEXT);
    let node;
    let updated = false;

    while ((node = walker.nextNode())) {
      const txt = (node.nodeValue || "").trim();
      if (!txt) continue;
      if (/Birim\\s*:/i.test(txt) || /(Hava Sıcaklığı|Hissedilen|Çiy Noktası|Yükseklik Sıcaklığı|Rüzgar|Toplam Yağış|Yağmur|Sağanak|Kar Yağışı|Kar Derinliği|Basınç|Nem|Bulut|Radyasyon|Toprak)/i.test(txt)) {
        if (!/^(Anlık|Konum|Koordinat|Semt|Mahalle|Saat Aralığı|Geçerlilik)/i.test(txt)) {
          if (node.nodeValue !== targetText) {
            node.nodeValue = targetText;
          }
          updated = true;
        }
      }
    }

    if (!updated) {
      const leafEls = cbar.querySelectorAll("div, span, strong, b, p");
      for (const el of leafEls) {
        if (el.children.length === 0) {
          const t = (el.textContent || "").trim();
          if (/Birim\\s*:/i.test(t) || /Sıcaklık|Rüzgar|Yağış|Basınç|Nem|Kar/i.test(t)) {
            if (!/Anlık|Konum|Koordinat|Semt|Mahalle|Geçerlilik/i.test(t)) {
              el.textContent = targetText;
              break;
            }
          }
        }
      }
    }
  }

  function handleSelectionEvent(ev) {
    const leftPanel = document.getElementById("ew-ecmwf-panel");
    const target = ev && ev.target;
    if (!target) return;
    if (leftPanel && !leftPanel.contains(target)) return;

    const parsed = parseCandidateFromElement(target);
    if (!parsed) return;

    selectedVar.name = parsed.name;
    selectedVar.unit = parsed.unit;

    writeCbarNameAndUnit();
    requestAnimationFrame(writeCbarNameAndUnit);
    setTimeout(writeCbarNameAndUnit, 30);
    setTimeout(writeCbarNameAndUnit, 120);
    setTimeout(writeCbarNameAndUnit, 300);
  }

  document.addEventListener("pointerdown", handleSelectionEvent, true);
  document.addEventListener("click", handleSelectionEvent, true);
  document.addEventListener("change", handleSelectionEvent, true);

  setInterval(writeCbarNameAndUnit, 250);
})();
</script>
<!-- EW_CBAR_INSTANT_NAME_UNIT_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", patch + "\n</body>", 1)
else:
    html = html + "\n" + patch

p.write_text(html, encoding="utf-8")
print("Applied instant CBAR variable name + unit patch.")
