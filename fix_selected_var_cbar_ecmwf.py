from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

MARKER_START = "<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_START -->"
MARKER_END = "<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_END -->"

if MARKER_START in html and MARKER_END in html:
    s = html.index(MARKER_START)
    e = html.index(MARKER_END) + len(MARKER_END)
    html = html[:s] + html[e:]

patch = """<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_START -->
<script>
(function () {
  if (window.__ewSyncLeftVarToCbarEcmwf) return;
  window.__ewSyncLeftVarToCbarEcmwf = true;

  const VAR_SPECS = [
    { match: /toplam ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, code: "precipitation", unit: "mm", min: 0, max: 50, grad: "linear-gradient(90deg, #0f172a, #0284c7, #22c55e, #eab308, #dc2626)" },
    { match: /ya[ğg]mur miktar[ıi]|rain/i, code: "rain", unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a, #0369a1, #06b6d4, #22c55e, #eab308)" },
    { match: /sa[ğg]anak ya[ğg][ıi][şs]|showers/i, code: "showers", unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a, #0284c7, #38bdf8, #a855f7, #ef4444)" },
    { match: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, code: "snowfall", unit: "cm", min: 0, max: 30, grad: "linear-gradient(90deg, #0f172a, #38bdf8, #bae6fd, #e2e8f0, #ffffff)" },
    { match: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, code: "snow_depth", unit: "m", min: 0, max: 2, grad: "linear-gradient(90deg, #0f172a, #0284c7, #7dd3fc, #e0f2fe, #ffffff)" },
    { match: /buharla[şs]ma|terleme|evapotranspiration|et0/i, code: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 10, grad: "linear-gradient(90deg, #1e293b, #06b6d4, #22c55e, #eab308, #f97316)" },
    { match: /hissedilen|apparent_temperature/i, code: "apparent_temperature", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #f97316, #dc2626)" },
    { match: /[çc]iy noktas[ıi]|dew_point/i, code: "dew_point_2m", unit: "°C", min: -10, max: 30, grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #ef4444)" },
    { match: /s[ıi]cakl[ıi]k|temperature/i, code: "temperature_2m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #f97316, #dc2626)" },
    { match: /r[üu]zgar|wind/i, code: "wind_speed_10m", unit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a, #06b6d4, #22c55e, #eab308, #ef4444)" },
    { match: /bas[ıi]n[çc]|pressure|hpa/i, code: "surface_pressure", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed, #2563eb, #06b6d4, #22c55e, #eab308)" },
    { match: /nem|humidity/i, code: "relative_humidity_2m", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412, #eab308, #22c55e, #06b6d4, #2563eb)" }
  ];

  const currentSelection = {
    name: "2 m Hava Sıcaklığı",
    code: "temperature_2m",
    unit: "°C",
    min: -10,
    max: 40,
    grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #f97316, #dc2626)",
    lastVal: null,
    lat: 41.0082,
    lon: 28.9784
  };

  function resolveSpec(labelText, unitText) {
    const cleanName = (labelText || "").replace(/\\s+/g, " ").trim();
    const cleanUnit = (unitText || "").replace(/\\s+/g, " ").trim();
    for (const s of VAR_SPECS) {
      if (s.match.test(cleanName)) {
        return {
          name: cleanName || s.code,
          code: s.code,
          unit: cleanUnit || s.unit,
          min: s.min,
          max: s.max,
          grad: s.grad
        };
      }
    }
    return {
      name: cleanName || "Seçili Değişken",
      code: cleanName.toLowerCase().replace(/[^a-z0-9_]+/g, "_") || "temperature_2m",
      unit: cleanUnit || "Birim",
      min: 0,
      max: 100,
      grad: "linear-gradient(90deg, #1d4ed8, #06b6d4, #22c55e, #eab308, #dc2626)"
    };
  }

  function extractCoords() {
    const txt = document.body.innerText || "";
    const m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      currentSelection.lat = parseFloat(m[1]);
      currentSelection.lon = parseFloat(m[2]);
    }
  }

  function formatTicks(min, max, unit) {
    const vals = [
      min,
      min + (max - min) * 0.25,
      min + (max - min) * 0.5,
      min + (max - min) * 0.75,
      max
    ];
    return vals.map(v => {
      const num = Number.isInteger(v) ? String(v) : v.toFixed(1).replace(/\\.0$/, "");
      return `${num} ${unit}`;
    });
  }

  function applyToUi() {
    const ticks = formatTicks(currentSelection.min, currentSelection.max, currentSelection.unit);
    const valStr = typeof currentSelection.lastVal === "number" && Number.isFinite(currentSelection.lastVal)
      ? `${currentSelection.lastVal.toFixed(1)} ${currentSelection.unit}`
      : `— ${currentSelection.unit}`;

    const epStatus = document.getElementById("ew-ep-status");
    if (epStatus) {
      epStatus.textContent = `ECMWF (${currentSelection.code}) · ${currentSelection.unit}`;
    }

    const cbarBox = document.getElementById("ew-exact-cbar-box") || document.getElementById("ew-restored-cbar");
    if (cbarBox) {
      const walker = document.createTreeWalker(cbarBox, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        const t = (node.nodeValue || "").trim();
        if (!t) continue;
        if (/Birim\\s*:/i.test(t) || /Sıcaklık|Yağış|Nem|Rüzgar|Basınç|Kar|Hissedilen|Çiy|Buharlaşma/i.test(t)) {
          if (!/Anlık\\s*:/i.test(t) && !/Konum\\s*:/i.test(t) && !/Koordinat/i.test(t)) {
            node.nodeValue = `${currentSelection.name} · Birim: ${currentSelection.unit}`;
          }
        } else if (/^Anlık\\s*:/i.test(t)) {
          node.nodeValue = `Anlık: ${valStr}`;
        }
      }
      cbarBox.querySelectorAll("*").forEach(el => {
        if (el.children.length === 0) {
          const txt = (el.textContent || "").trim();
          if (/^-?\\d+(?:\\.\\d+)?\\s*(°C|mm|cm|m|km\\/s|hPa|%)$/i.test(txt)) {
            const idx = Array.from(el.parentElement ? el.parentElement.children : []).indexOf(el);
            if (idx >= 0 && idx < ticks.length) el.textContent = ticks[idx];
          } else if (/^Anlık\\s*:/i.test(txt)) {
            el.textContent = `Anlık: ${valStr}`;
          }
        }
        const bg = getComputedStyle(el).backgroundImage || "";
        if (bg.includes("gradient")) {
          el.style.setProperty("background", currentSelection.grad, "important");
        }
      });
    }
  }

  async function fetchSelectedEcmwfValue() {
    extractCoords();
    const url =
      `https://api.open-meteo.com/v1/ecmwf` +
      `?latitude=${encodeURIComponent(currentSelection.lat)}` +
      `&longitude=${encodeURIComponent(currentSelection.lon)}` +
      `&hourly=${encodeURIComponent(currentSelection.code)}` +
      `&timezone=auto&forecast_days=2`;
    try {
      const resp = await fetch(url);
      if (!resp.ok) return;
      const data = await resp.json();
      const arr = data && data.hourly && data.hourly[currentSelection.code];
      if (Array.isArray(arr) && arr.length > 0) {
        const times = (data.hourly && data.hourly.time) || [];
        const nowIso = new Date().toISOString().slice(0, 13);
        let idx = times.findIndex(t => typeof t === "string" && t.startsWith(nowIso));
        if (idx < 0) idx = 0;
        const val = Number(arr[idx]);
        if (Number.isFinite(val)) {
          currentSelection.lastVal = val;
          applyToUi();
        }
      }
    } catch (_) {}
  }

  function syncFromActiveLeftItem() {
    const activeItem = document.querySelector("#ew-ep-list .ew-ep-item.active");
    if (!activeItem) return;
    const spans = activeItem.querySelectorAll("span");
    const name = spans[0] ? spans[0].textContent : activeItem.textContent;
    const unit = spans[1] ? spans[1].textContent : "";
    const spec = resolveSpec(name, unit);
    if (spec.name !== currentSelection.name || spec.code !== currentSelection.code) {
      currentSelection.name = spec.name;
      currentSelection.code = spec.code;
      currentSelection.unit = spec.unit;
      currentSelection.min = spec.min;
      currentSelection.max = spec.max;
      currentSelection.grad = spec.grad;
      currentSelection.lastVal = null;
      applyToUi();
      fetchSelectedEcmwfValue();
    } else {
      applyToUi();
    }
  }

  document.addEventListener("click", function (ev) {
    const item = ev.target && ev.target.closest ? ev.target.closest("#ew-ep-list .ew-ep-item") : null;
    if (item) {
      const spans = item.querySelectorAll("span");
      const name = spans[0] ? spans[0].textContent : item.textContent;
      const unit = spans[1] ? spans[1].textContent : "";
      const spec = resolveSpec(name, unit);
      currentSelection.name = spec.name;
      currentSelection.code = spec.code;
      currentSelection.unit = spec.unit;
      currentSelection.min = spec.min;
      currentSelection.max = spec.max;
      currentSelection.grad = spec.grad;
      currentSelection.lastVal = null;
      setTimeout(() => {
        applyToUi();
        fetchSelectedEcmwfValue();
      }, 60);
    }
  }, true);

  setInterval(syncFromActiveLeftItem, 600);
  setInterval(fetchSelectedEcmwfValue, 5000);
  setTimeout(() => {
    syncFromActiveLeftItem();
    fetchSelectedEcmwfValue();
  }, 400);
})();
</script>
<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", patch + "\n</body>", 1)
else:
    html = html + "\n" + patch

p.write_text(html, encoding="utf-8")
print("Patched index.html successfully.")
