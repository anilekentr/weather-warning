from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_BC_EXACT_SYNC_START -->", "<!-- EW_BC_EXACT_SYNC_END -->"),
    ("<!-- EW_RAIN_CBAR_HARD_START -->", "<!-- EW_RAIN_CBAR_HARD_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

hard_block = """<!-- EW_RAIN_CBAR_HARD_START -->
<script>
(function () {
  if (window.__ewRainCbarHard) return;
  window.__ewRainCbarHard = true;

  const SPECS = [
    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, code: "rain", unit: "mm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #0369a1 28%, #06b6d4 56%, #22c55e 80%, #eab308 100%)" },
    { re: /toplam ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, code: "precipitation", unit: "mm", min: 0, max: 30, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 28%, #06b6d4 56%, #22c55e 80%, #dc2626 100%)" },
    { re: /sa[ğg]anak|showers/i, code: "showers", unit: "mm", min: 0, max: 25, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 30%, #38bdf8 60%, #a855f7 85%, #ef4444 100%)" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, code: "snowfall", unit: "cm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #38bdf8 35%, #bae6fd 70%, #ffffff 100%)" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, code: "snow_depth", unit: "m", min: 0, max: 1.5, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 35%, #7dd3fc 70%, #ffffff 100%)" },
    { re: /buharla[şs]ma|terleme|et0/i, code: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 8, grad: "linear-gradient(90deg, #1e293b 0%, #06b6d4 40%, #22c55e 75%, #eab308 100%)" },
    { re: /180\\s*m.*r[üu]zgar/i, code: "wind_speed_180m", unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /120\\s*m.*r[üu]zgar/i, code: "wind_speed_120m", unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /80\\s*m.*r[üu]zgar/i,  code: "wind_speed_80m",  unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /hamle|gust/i,           code: "wind_gusts_10m",  unit: "km/s", min: 0, max: 120, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /r[üu]zgar|wind/i,       code: "wind_speed_10m",  unit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, code: "surface_pressure", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /nem|humidity/i,       code: "relative_humidity_2m", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)" },
    { re: /bulut|cloud/i,         code: "cloud_cover",     unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)" },
    { re: /radyasyon|radiation|solar/i, code: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000, grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)" },
    { re: /toprak|soil/i,         code: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, code: "temperature_2m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" }
  ];

  const st = {
    name: "Yağmur Miktarı",
    code: "rain",
    unit: "mm",
    min: 0,
    max: 20,
    grad: "linear-gradient(90deg, #0b132b 0%, #0369a1 28%, #06b6d4 56%, #22c55e 80%, #eab308 100%)",
    val: 0,
    lat: 41.0082,
    lon: 28.9784,
    lastReq: ""
  };

  function pickSpec(rawName, rawUnit) {
    const clean = (rawName || "").replace(/\\s+/g, " ").trim();
    const uClean = (rawUnit || "").replace(/\\s+/g, " ").trim();
    for (const s of SPECS) {
      if (s.re.test(clean)) {
        return {
          name: clean || s.code,
          code: s.code,
          unit: (uClean && !/^(Birim|—|-)$/i.test(uClean)) ? uClean : s.unit,
          min: s.min,
          max: s.max,
          grad: s.grad
        };
      }
    }
    return null;
  }

  function fmt(n) {
    if (typeof n !== "number" || !Number.isFinite(n)) return "0";
    if (Math.abs(n) >= 100) return n.toFixed(0);
    return n.toFixed(1).replace(/\\.0$/, "");
  }

  function detectFromStatusAndPanel() {
    const stEl = document.getElementById("ew-ep-status");
    if (stEl) {
      const m = (stEl.textContent || "").match(/\\(([^)]+)\\)/);
      if (m && m[1]) {
        const code = m[1].trim();
        const found = SPECS.find(x => x.code === code);
        if (found) {
          const panel = document.getElementById("ew-ecmwf-panel");
          let matchedName = st.name;
          if (panel) {
            for (const item of panel.querySelectorAll(".ew-ep-item, button, li")) {
              const cls = (item.className || "").toString();
              const bg = getComputedStyle(item).backgroundColor || "";
              if (/\\bactive\\b|\\bselected\\b/i.test(cls) || bg.includes("2, 132, 199") || bg.includes("14, 165, 233")) {
                const sp = item.querySelectorAll("span");
                const txt = (sp.length ? sp[0].textContent : item.textContent || "").trim();
                if (txt && txt.length <= 80 && pickSpec(txt, "")) {
                  matchedName = txt;
                  break;
                }
              }
            }
          }
          if (st.code !== found.code || st.name !== matchedName) {
            st.code = found.code;
            st.name = matchedName;
            st.unit = found.unit;
            st.min = found.min;
            st.max = found.max;
            st.grad = found.grad;
            st.lastReq = "";
            fetchVal(true);
          }
        }
      }
    }
  }

  function syncCoordFromDom() {
    const box = document.getElementById("ew-exact-cbar-box");
    const txt = ((box && box.textContent) || "") + " " + (document.body.innerText || "");
    const m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const a = parseFloat(m[1]);
      const b = parseFloat(m[2]);
      if (Number.isFinite(a) && Number.isFinite(b)) {
        st.lat = a;
        st.lon = b;
      }
    }
  }

  function applyHard() {
    const box = document.getElementById("ew-exact-cbar-box");
    if (!box) return;

    const varLine = `${st.name} · Birim: ${st.unit}`;
    const valLine = `Anlık: ${fmt(st.val)} ${st.unit}`;
    const ticks = [0, 0.25, 0.5, 0.75, 1].map(k => `${fmt(st.min + (st.max - st.min) * k)} ${st.unit}`);

    const varEl = document.getElementById("ew-bc-var");
    if (varEl && varEl.textContent !== varLine) {
      varEl.textContent = varLine;
    }

    const valEl = document.getElementById("ew-bc-val");
    if (valEl && valEl.textContent !== valLine) {
      valEl.textContent = valLine;
    }

    const gradEl = document.getElementById("ew-bc-grad");
    if (gradEl && st.grad) {
      gradEl.style.setProperty("background", st.grad, "important");
    }

    // CBAR icindeki tum text node'lari da zorla esitle (icerideki baska span/div varsa)
    const walker = document.createTreeWalker(box, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walker.nextNode())) {
      const t = (n.nodeValue || "").trim();
      if (!t) continue;
      if (/Birim\\s*:/i.test(t) || /(Hava Sıcaklığı|Hissedilen|Çiy Noktası|Yükseklik Sıcaklığı|Yağmur Miktarı|Toplam Yağış|Sağanak|Kar Yağışı|Kar Derinliği|Rüzgar|Basınç|Nem|Bulut|Radyasyon|Toprak)/i.test(t)) {
        if (!/^(Anlık|Konum|Koordinat|Semt|Mahalle|Saat Aralığı|Geçerlilik)/i.test(t) && n.nodeValue !== varLine) {
          n.nodeValue = varLine;
        }
      } else if (/^Anlık\\s*:/i.test(t) && n.nodeValue !== valLine) {
        n.nodeValue = valLine;
      }
    }

    // Olcek etiketlerini guncelle
    const candidates = Array.from(box.querySelectorAll("div, span")).filter(el =>
      el.children.length === 0 &&
      !["ew-bc-var", "ew-bc-val", "ew-bc-meta", "ew-bc-time"].includes(el.id) &&
      /^-?\\d+(?:\\.\\d+)?(?:\\s*(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²|°))?$/i.test((el.textContent || "").trim())
    );
    if (candidates.length >= 2) {
      candidates.forEach((el, idx) => {
        const targetTick = idx === candidates.length - 1
          ? ticks[ticks.length - 1]
          : ticks[Math.min(idx, ticks.length - 1)];
        if (el.textContent !== targetTick) el.textContent = targetTick;
      });
    }
  }

  async function fetchVal(force) {
    syncCoordFromDom();
    const reqKey = `${st.code}|${st.lat.toFixed(3)}|${st.lon.toFixed(3)}`;
    if (!force && reqKey === st.lastReq) {
      applyHard();
      return;
    }
    st.lastReq = reqKey;

    const endpoints = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.code)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.code)}&timezone=auto&forecast_days=2`
    ];

    for (const url of endpoints) {
      try {
        const res = await fetch(url);
        if (!res.ok) continue;
        const json = await res.json();
        const arr = json && json.hourly && json.hourly[st.code];
        const times = (json && json.hourly && json.hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const hourTag = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(hourTag));
          if (idx < 0) idx = 0;
          const num = Number(arr[idx]);
          if (Number.isFinite(num)) {
            st.val = num;
            applyHard();
            return;
          }
        }
      } catch (_) {}
    }
    applyHard();
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const item = ev.target.closest(".ew-ep-item, button, li");
    if (!item) return;
    const spans = item.querySelectorAll("span");
    const rawName = (spans.length ? spans[0].textContent : item.textContent || "").trim();
    const rawUnit = (spans.length > 1 ? spans[1].textContent : "").trim();
    const spec = pickSpec(rawName, rawUnit);
    if (!spec) return;

    st.name = spec.name;
    st.code = spec.code;
    st.unit = spec.unit;
    st.min = spec.min;
    st.max = spec.max;
    st.grad = spec.grad;
    st.lastReq = "";

    applyHard();
    fetchVal(true);
    setTimeout(applyHard, 50);
    setTimeout(applyHard, 180);
    setTimeout(applyHard, 450);
  }, true);

  setInterval(() => {
    detectFromStatusAndPanel();
    applyHard();
  }, 80);

  setInterval(() => fetchVal(false), 4000);
  setTimeout(() => {
    detectFromStatusAndPanel();
    fetchVal(true);
    applyHard();
  }, 200);
})();
</script>
<!-- EW_RAIN_CBAR_HARD_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", hard_block + "\n</body>", 1)
else:
    html = html + "\n" + hard_block

p.write_text(html, encoding="utf-8")
print("Applied EW_RAIN_CBAR_HARD successfully.")
