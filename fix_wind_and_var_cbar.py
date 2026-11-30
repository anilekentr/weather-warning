from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

START_TAG = "<!-- EW_FORCE_VAR_CBAR_V2_START -->"
END_TAG = "<!-- EW_FORCE_VAR_CBAR_V2_END -->"

if START_TAG in html and END_TAG in html:
    html = html[:html.index(START_TAG)] + html[html.index(END_TAG) + len(END_TAG):]

block = """<!-- EW_FORCE_VAR_CBAR_V2_START -->
<script>
(function () {
  if (window.__ewForceVarCbarV2) return;
  window.__ewForceVarCbarV2 = true;

  const PRESETS = [
    { re: /r[üu]zgar|wind|gust|hamle/i, code: "wind_speed_10m", unit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a, #0284c7, #06b6d4, #22c55e, #eab308, #ef4444)" },
    { re: /toplam ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, code: "precipitation", unit: "mm", min: 0, max: 50, grad: "linear-gradient(90deg, #0f172a, #0284c7, #22c55e, #eab308, #dc2626)" },
    { re: /ya[ğg]mur|rain/i, code: "rain", unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a, #0369a1, #06b6d4, #22c55e, #eab308)" },
    { re: /sa[ğg]anak|showers/i, code: "showers", unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a, #0284c7, #38bdf8, #a855f7, #ef4444)" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, code: "snowfall", unit: "cm", min: 0, max: 30, grad: "linear-gradient(90deg, #0f172a, #38bdf8, #bae6fd, #e2e8f0, #ffffff)" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, code: "snow_depth", unit: "m", min: 0, max: 2, grad: "linear-gradient(90deg, #0f172a, #0284c7, #7dd3fc, #e0f2fe, #ffffff)" },
    { re: /buharla[şs]ma|terleme|evapotranspiration|et0/i, code: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 10, grad: "linear-gradient(90deg, #1e293b, #06b6d4, #22c55e, #eab308, #f97316)" },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, code: "surface_pressure", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed, #2563eb, #06b6d4, #22c55e, #eab308)" },
    { re: /nem|humidity/i, code: "relative_humidity_2m", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412, #eab308, #22c55e, #06b6d4, #2563eb)" },
    { re: /bulut|cloud/i, code: "cloud_cover", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a, #334155, #64748b, #cbd5e1, #f8fafc)" },
    { re: /radyasyon|radiation|solar|shortwave/i, code: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000, grad: "linear-gradient(90deg, #0f172a, #1d4ed8, #eab308, #f97316, #dc2626)" },
    { re: /toprak|soil/i, code: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40, grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #dc2626)" },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, code: "temperature_2m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #f97316, #dc2626)" }
  ];

  const state = {
    label: "2 m Hava Sıcaklığı",
    code: "temperature_2m",
    unit: "°C",
    min: -10,
    max: 40,
    grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #f97316, #dc2626)",
    value: null,
    lat: 41.0082,
    lon: 28.9784,
    lastFetchKey: ""
  };

  function matchPreset(text, explicitUnit) {
    const clean = (text || "").replace(/\\s+/g, " ").trim();
    for (const pr of PRESETS) {
      if (pr.re.test(clean)) {
        return {
          label: clean || pr.code,
          code: pr.code,
          unit: (explicitUnit && explicitUnit.trim()) || pr.unit,
          min: pr.min,
          max: pr.max,
          grad: pr.grad
        };
      }
    }
    return null;
  }

  function setSelectionFromEl(el) {
    if (!el) return;
    const spans = el.querySelectorAll("span");
    const rawName = spans.length ? spans[0].textContent : el.textContent;
    const rawUnit = spans.length > 1 ? spans[1].textContent : "";
    const matched = matchPreset(rawName, rawUnit);
    if (!matched) return;
    if (matched.label !== state.label || matched.code !== state.code) {
      state.label = matched.label;
      state.code = matched.code;
      state.unit = matched.unit;
      state.min = matched.min;
      state.max = matched.max;
      state.grad = matched.grad;
      state.value = null;
      state.lastFetchKey = "";
      paintAll();
      loadValue();
    }
  }

  function detectActiveFromPanel() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return;
    const candidates = panel.querySelectorAll("button, [role='button'], .ew-ep-item, li, div");
    for (const el of candidates) {
      const cls = (el.className || "").toString();
      const aria = el.getAttribute("aria-selected");
      const bg = getComputedStyle(el).backgroundColor || "";
      const isSelected =
        aria === "true" ||
        /\\bactive\\b|\\bselected\\b/i.test(cls) ||
        bg.includes("2, 132, 199") ||
        bg.includes("14, 165, 233") ||
        bg.includes("37, 99, 235");
      if (isSelected) {
        const txt = (el.textContent || "").trim();
        if (txt.length >= 2 && txt.length <= 80 && matchPreset(txt, "")) {
          setSelectionFromEl(el);
          return;
        }
      }
    }
  }

  function readCoords() {
    const txt = document.body.innerText || "";
    const m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const lat = parseFloat(m[1]);
      const lon = parseFloat(m[2]);
      if (Number.isFinite(lat) && Number.isFinite(lon)) {
        state.lat = lat;
        state.lon = lon;
      }
    }
  }

  function buildScaleLabels() {
    const steps = [0, 0.25, 0.5, 0.75, 1];
    return steps.map(s => {
      const v = state.min + (state.max - state.min) * s;
      const num = Number.isInteger(v) ? String(v) : v.toFixed(1).replace(/\\.0$/, "");
      return `${num} ${state.unit}`;
    });
  }

  function paintAll() {
    const epStatus = document.getElementById("ew-ep-status");
    if (epStatus) {
      epStatus.textContent = `ECMWF (${state.code}) · ${state.unit}`;
    }

    const cbar =
      document.getElementById("ew-exact-cbar-box") ||
      document.getElementById("ew-restored-cbar") ||
      document.getElementById("ew-cbar");
    if (!cbar) return;

    const labels = buildScaleLabels();
    const valText =
      typeof state.value === "number" && Number.isFinite(state.value)
        ? `Anlık: ${state.value.toFixed(1)} ${state.unit}`
        : `Anlık: — ${state.unit}`;

    const walker = document.createTreeWalker(cbar, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walker.nextNode())) {
      const t = (n.nodeValue || "").trim();
      if (!t) continue;
      if (/^Anlık\\s*:/i.test(t)) {
        n.nodeValue = valText;
      } else if (/Birim\\s*:/i.test(t) || /Sıcaklık|Rüzgar|Yağış|Basınç|Nem|Bulut|Radyasyon|Toprak|Kar|Hissedilen|Çiy|Buharlaşma/i.test(t)) {
        if (!/Koordinat|Konum|Semt|Mahalle|Saat Aralığı|Geçerlilik|Pazartesi|Salı|Çarşamba|Perşembe|Cuma|Cumartesi|Pazar/i.test(t)) {
          n.nodeValue = `${state.label} · Birim: ${state.unit}`;
        }
      }
    }

    cbar.querySelectorAll("*").forEach(el => {
      if (el.children.length === 0) {
        const txt = (el.textContent || "").trim();
        if (/^-?\\d+(?:\\.\\d+)?\\s*(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²)$/i.test(txt)) {
          const sibs = el.parentElement ? Array.from(el.parentElement.children) : [];
          const idx = sibs.indexOf(el);
          if (idx >= 0 && idx < labels.length) {
            el.textContent = labels[idx];
          }
        } else if (/^Anlık\\s*:/i.test(txt)) {
          el.textContent = valText;
        }
      }
      const bg = getComputedStyle(el).backgroundImage || "";
      if (bg.includes("linear-gradient")) {
        el.style.setProperty("background", state.grad, "important");
      }
    });
  }

  async function loadValue() {
    readCoords();
    const key = `${state.code}|${state.lat.toFixed(3)}|${state.lon.toFixed(3)}`;
    if (key === state.lastFetchKey && typeof state.value === "number") {
      paintAll();
      return;
    }
    state.lastFetchKey = key;

    const url =
      `https://api.open-meteo.com/v1/ecmwf` +
      `?latitude=${encodeURIComponent(state.lat)}` +
      `&longitude=${encodeURIComponent(state.lon)}` +
      `&hourly=${encodeURIComponent(state.code)}` +
      `&timezone=auto&forecast_days=2`;

    try {
      const r = await fetch(url);
      if (!r.ok) return;
      const d = await r.json();
      const arr = d && d.hourly && d.hourly[state.code];
      const times = (d && d.hourly && d.hourly.time) || [];
      if (Array.isArray(arr) && arr.length > 0) {
        const prefix = new Date().toISOString().slice(0, 13);
        let idx = times.findIndex(t => typeof t === "string" && t.startsWith(prefix));
        if (idx < 0) idx = 0;
        const num = Number(arr[idx]);
        if (Number.isFinite(num)) {
          state.value = num;
          paintAll();
        }
      }
    } catch (_) {}
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const target = ev.target.closest("button, [role='button'], .ew-ep-item, li, div");
    if (target) {
      const txt = (target.textContent || "").trim();
      if (txt.length >= 2 && txt.length <= 80 && matchPreset(txt, "")) {
        setSelectionFromEl(target);
        setTimeout(() => {
          paintAll();
          loadValue();
        }, 80);
      }
    }
  }, true);

  setInterval(() => {
    detectActiveFromPanel();
    paintAll();
  }, 350);

  setInterval(loadValue, 4000);
  setTimeout(() => {
    detectActiveFromPanel();
    paintAll();
    loadValue();
  }, 300);
})();
</script>
<!-- EW_FORCE_VAR_CBAR_V2_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", block + "\n</body>", 1)
else:
    html = html + "\n" + block

p.write_text(html, encoding="utf-8")
print("Updated index.html with EW_FORCE_VAR_CBAR_V2")
