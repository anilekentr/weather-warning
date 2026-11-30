import pathlib, re, subprocess

p = pathlib.Path("index.html")
h = p.read_text(encoding="utf-8", errors="ignore")

# 1. renderRealField icinde bozulan '0;' satirini onar ve cols / blur degerlerini duzelt
fn_pat = re.compile(r"(function renderRealField\(map,\s*spec\)\s*\{)(.*?)(\n  \})", flags=re.S)
m = fn_pat.search(h)
if m:
    body = m.group(2)
    body = re.sub(r"\n\s*0;\s*\n(\s*const rows\s*=)", r"\n\1", body, count=1)
    if "const cols =" not in body:
        body = re.sub(r"(\n\s*const rows\s*=)", r"\n    const cols = 180;\1", body, count=1)
    else:
        body = re.sub(r"const cols\s*=\s*\d+\s*;", "const cols = 180;", body)
    body = re.sub(r'ctx\.filter\s*=\s*["\']blur\(\d+px\)["\']\s*;', 'ctx.filter = "blur(44px)";', body)
    h = h[:m.start()] + m.group(1) + body + m.group(3) + h[m.end():]

# 2. Dikdortgen kenar/golge kalintilarini temizle ve konum satir sirasini sabitle
h = re.sub(r'<style id="ew-meteo-smooth-clean">.*?</style>\s*', "", h, flags=re.S | re.I)
css = """<style id="ew-meteo-smooth-clean">
  #ew-real-canvas,
  #ew-color-overlay,
  .leaflet-overlay-pane canvas {
    border: none !important;
    outline: none !important;
    box-shadow: none !important;
  }
  .ew-geo-stack {
    display: flex !important;
    flex-direction: column !important;
    gap: 2px !important;
  }
  .ew-geo-country { order: 1 !important; }
  .ew-geo-city-district { order: 2 !important; }
  .ew-geo-neighborhood { order: 3 !important; }
</style>"""

if re.search(r"</head>", h, flags=re.I):
    h = re.sub(r"(</head>)", lambda x: css + "\n" + x.group(1), h, count=1, flags=re.I)
else:
    h = css + "\n" + h

# 3. Ulke (ustte) -> Il/Ilce veya Acik Alan / Deniz (ortada) -> Semt/Mahalle (altta) senkronu
h = re.sub(r'<script id="ew-geo-hierarchy-sync">.*?</script>\s*', "", h, flags=re.S | re.I)
js_sync = """<script id="ew-geo-hierarchy-sync">
(function() {
  if (window.__ewGeoHierarchySync) return;
  window.__ewGeoHierarchySync = true;

  function placeRows(container) {
    if (!container) return null;
    container.classList.add("ew-geo-stack");

    let midEl = Array.from(container.children).find(el =>
      /açık alan\s*\/\s*deniz|acik alan\s*\/\s*deniz/i.test((el.textContent || "").trim())
    ) || container.querySelector("[data-ew-geo='mid']");

    let countryEl = container.querySelector("[data-ew-geo='country']")
      || (midEl && midEl.previousElementSibling);
    let hoodEl = container.querySelector("[data-ew-geo='hood']")
      || (midEl && midEl.nextElementSibling);

    if (!countryEl) {
      countryEl = document.createElement("div");
      if (midEl) midEl.insertAdjacentElement("beforebegin", countryEl);
      else container.prepend(countryEl);
    }
    if (!midEl) {
      midEl = document.createElement("div");
      countryEl.insertAdjacentElement("afterend", midEl);
    }
    if (!hoodEl) {
      hoodEl = document.createElement("div");
      midEl.insertAdjacentElement("afterend", hoodEl);
    }

    countryEl.setAttribute("data-ew-geo", "country");
    midEl.setAttribute("data-ew-geo", "mid");
    hoodEl.setAttribute("data-ew-geo", "hood");

    countryEl.classList.add("ew-geo-country");
    midEl.classList.add("ew-geo-city-district");
    hoodEl.classList.add("ew-geo-neighborhood");

    if (countryEl.nextElementSibling !== midEl) {
      countryEl.insertAdjacentElement("afterend", midEl);
    }
    if (midEl.nextElementSibling !== hoodEl) {
      midEl.insertAdjacentElement("afterend", hoodEl);
    }
    return { countryEl, midEl, hoodEl };
  }

  function applyGeoFromAddress(addr) {
    const seaNode = Array.from(document.querySelectorAll("div, span, p, li")).find(el =>
      el.children.length === 0 && /açık alan\s*\/\s*deniz|acik alan\s*\/\s*deniz/i.test((el.textContent || "").trim())
    );
    const host = (seaNode && seaNode.parentElement)
      || document.querySelector("#ew-dual-panel, #ew-click-box, [id*='right-panel']");
    if (!host) return;

    const rows = placeRows(host);
    if (!rows) return;

    const a = addr || {};
    const country = (a.country || "").trim() || "—";
    const il = (a.province || a.state || a.city || a.region || "").trim();
    const ilce = (a.district || a.county || a.town || a.city_district || a.municipality || "").trim();
    const ilIlce = [il, ilce].filter(Boolean).join(" / ");
    const semtMah = (a.neighbourhood || a.suburb || a.quarter || a.hamlet || a.village || "").trim();

    rows.countryEl.textContent = country;
    rows.midEl.textContent = ilIlce || "Açık Alan / Deniz";
    rows.hoodEl.textContent = semtMah || "—";
  }

  const origFetch = window.fetch;
  if (typeof origFetch === "function") {
    window.fetch = function(...args) {
      const reqUrl = typeof args[0] === "string" ? args[0] : (args[0] && args[0].url) || "";
      const resP = origFetch.apply(this, args);
      if (reqUrl.includes("nominatim.openstreetmap.org/reverse")) {
        resP.then(r => r && r.clone ? r.clone().json().catch(() => null) : null)
          .then(j => {
            if (j && j.address) applyGeoFromAddress(j.address);
          })
          .catch(() => {});
      }
      return resP;
    };
  }
})();
</script>"""

if re.search(r"</body>", h, flags=re.I):
    h = re.sub(r"(</body>)", lambda x: js_sync + "\n" + x.group(1), h, count=1, flags=re.I)
else:
    h = h + "\n" + js_sync

p.write_text(h, encoding="utf-8")

bad = []
for i, m in enumerate(re.finditer(r"<script\b([^>]*)>(.*?)</script>", h, flags=re.S | re.I), 1):
    if not re.search(r"\bsrc\s*=", m.group(1), re.I):
        r = subprocess.run(["node", "--check", "-"], input=m.group(2), text=True, capture_output=True)
        if r.returncode != 0:
            err_lines = [
                ln.strip()
                for ln in ((r.stderr or "") + "\n" + (r.stdout or "")).splitlines()
                if ln.strip() and not ln.strip().startswith("Node.js v") and "at process." not in ln
            ]
            bad.append((i, err_lines[-1] if err_lines else "syntax error"))

print("KIRIK:", len(bad), bad)
