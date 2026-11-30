from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for start_tag, end_tag in [
    ("<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_START -->", "<!-- EW_SYNC_LEFT_VAR_TO_CBAR_AND_ECMWF_END -->"),
    ("<!-- EW_FORCE_VAR_CBAR_V2_START -->", "<!-- EW_FORCE_VAR_CBAR_V2_END -->"),
    ("<!-- EW_CBAR_INSTANT_NAME_UNIT_START -->", "<!-- EW_CBAR_INSTANT_NAME_UNIT_END -->"),
    ("<!-- EW_CBAR_VAR_VALUE_SYNC_START -->", "<!-- EW_CBAR_VAR_VALUE_SYNC_END -->"),
    ("<!-- EW_BC_EXACT_SYNC_START -->", "<!-- EW_BC_EXACT_SYNC_END -->"),
]:
    while start_tag in html and end_tag in html:
        s = html.index(start_tag)
        e = html.index(end_tag) + len(end_tag)
        html = html[:s] + html[e:]

block = """<!-- EW_BC_EXACT_SYNC_START -->
<script>
(function () {
  if (window.__ewBcExactSync) return;
  window.__ewBcExactSync = true;

  const DEFS = [
    { re: /180\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_180m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /120\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_120m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /100\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_100m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /80\\s*m.*s[ıi]cakl[ıi]k/i,  param: "temperature_80m",  unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /hissedilen/i,              param: "apparent_temperature", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /[çc]iy noktas[ıi]/i,         param: "dew_point_2m",     unit: "°C", min: -10, max: 30, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /s[ıi]cakl[ıi]k|temperature/i, param: "temperature_2m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },

    { re: /180\\s*m.*r[üu]zgar/i,     param: "wind_speed_180m",  unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)" },
    { re: /120\\s*m.*r[üu]zgar/i,     param: "wind_speed_120m",  unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)" },
    { re: /80\\s*m.*r[üu]zgar/i,      param: "wind_speed_80m",   unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)" },
    { re: /hamle|gust/i,              param: "wind_gusts_10m",   unit: "km/s", min: 0, max: 120, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)" },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", unit: "°", min: 0, max: 360, grad: "linear-gradient(90deg, #0284c7 0%, #22c55e 33%, #eab308 66%, #ef4444 100%)" },
    { re: /r[üu]zgar|wind/i,          param: "wind_speed_10m",   unit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)" },

    { re: /ya[ğg]mur/i,               param: "rain",             unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a 0%, #0369a1 30%, #06b6d4 60%, #22c55e 85%, #eab308 100%)" },
    { re: /sa[ğg]anak/i,              param: "showers",          unit: "mm", min: 0, max: 40, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 30%, #38bdf8 60%, #a855f7 85%, #ef4444 100%)" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b/i, param: "snowfall", unit: "cm", min: 0, max: 30, grad: "linear-gradient(90deg, #0f172a 0%, #38bdf8 35%, #bae6fd 70%, #ffffff 100%)" },
    { re: /kar derinli[ğg]i|\\bsd\\b/i, param: "snow_depth",    unit: "m",  min: 0, max: 2, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 35%, #7dd3fc 70%, #ffffff 100%)" },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 10, grad: "linear-gradient(90deg, #1e293b 0%, #06b6d4 40%, #22c55e 75%, #eab308 100%)" },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", unit: "mm", min: 0, max: 50, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #dc2626 100%)" },

    { re: /deniz seviyesi.*bas[ıi]n[çc]|mslp/i, param: "pressure_msl", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /nem|humidity/i,          param: "relative_humidity_2m", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)" },
    { re: /bulut|cloud/i,            param: "cloud_cover",      unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)" },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000, grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)" },
    { re: /toprak|soil/i,            param: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" }
  ];

  const cur = {
    name: "2 m Hava Sıcaklığı",
    param: "temperature_2m",
    unit: "°C",
    min: -10,
    max: 40,
    grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)",
    val: null,
    lat: 41.0082,
    lon: 28.9784,
    lastKey: ""
  };

  function resolveDef(labelText, unitText) {
    const clean = (labelText || "").replace(/\\s+/g, " ").trim();
    const uClean = (unitText || "").replace(/\\s+/g, " ").trim();
    for (const d of DEFS) {
      if (d.re.test(clean)) {
        return {
          name: clean || d.param,
          param: d.param,
          unit: (uClean && !/^(Birim|—|-)$/i.test(uClean)) ? uClean : d.unit,
          min: d.min,
          max: d.max,
          grad: d.grad
        };
      }
    }
    return null;
  }

  function fmt(n) {
    if (typeof n !== "number" || !Number.isFinite(n)) return "—";
    if (Math.abs(n) >= 100) return n.toFixed(0);
    return n.toFixed(1).replace(/\\.0$/, "");
  }

  function syncCoords() {
    const cbar = document.getElementById("ew-exact-cbar-box");
    const meta = document.getElementById("ew-bc-meta");
    const srcText = ((meta && meta.textContent) || "") + " " + ((cbar && cbar.textContent) || "") + " " + (document.body.innerText || "");
    const m = srcText.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const lat = parseFloat(m[1]);
      const lon = parseFloat(m[2]);
      if (Number.isFinite(lat) && Number.isFinite(lon)) {
        cur.lat = lat;
        cur.lon = lon;
      }
    }
  }

  function paintBox() {
    const box = document.getElementById("ew-exact-cbar-box");
    if (!box) return;

    const varEl = document.getElementById("ew-bc-var");
    if (varEl) {
      const nextVar = `${cur.name} · Birim: ${cur.unit}`;
      if (varEl.textContent !== nextVar) varEl.textContent = nextVar;
    }

    const valEl = document.getElementById("ew-bc-val");
    if (valEl) {
      const valStr = typeof cur.val === "number" && Number.isFinite(cur.val)
        ? `${fmt(cur.val)} ${cur.unit}`
        : `— ${cur.unit}`;
      const nextVal = `Anlık: ${valStr}`;
      if (valEl.textContent !== nextVal) valEl.textContent = nextVal;
    }

    const gradEl = document.getElementById("ew-bc-grad");
    if (gradEl && cur.grad) {
      gradEl.style.setProperty("background", cur.grad, "important");
    }

    const tickVals = [0, 0.25, 0.5, 0.75, 1].map(r => `${fmt(cur.min + (cur.max - cur.min) * r)} ${cur.unit}`);
    const leaves = Array.from(box.querySelectorAll("div, span")).filter(el =>
      el.children.length === 0 &&
      el.id !== "ew-bc-var" &&
      el.id !== "ew-bc-val" &&
      el.id !== "ew-bc-meta" &&
      el.id !== "ew-bc-time"
    );
    const tickEls = leaves.filter(el => /^-?\\d+(?:\\.\\d+)?(?:\\s*(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²|°))?$/i.test((el.textContent || "").trim()));
    if (tickEls.length >= 2) {
      tickEls.forEach((el, idx) => {
        const mapped = idx === tickEls.length - 1
          ? tickVals[tickVals.length - 1]
          : tickVals[Math.min(idx, tickVals.length - 1)];
        if (el.textContent !== mapped) el.textContent = mapped;
      });
    }
  }

  async function fetchLiveVal(force) {
    syncCoords();
    const key = `${cur.param}|${cur.lat.toFixed(3)}|${cur.lon.toFixed(3)}`;
    if (!force && key === cur.lastKey && typeof cur.val === "number") {
      paintBox();
      return;
    }
    cur.lastKey = key;

    const urls = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(cur.lat)}&longitude=${encodeURIComponent(cur.lon)}&hourly=${encodeURIComponent(cur.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(cur.lat)}&longitude=${encodeURIComponent(cur.lon)}&hourly=${encodeURIComponent(cur.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of urls) {
      try {
        const res = await fetch(url);
        if (!res.ok) continue;
        const data = await res.json();
        const hourly = data && data.hourly;
        const arr = hourly && hourly[cur.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const nowPrefix = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(nowPrefix));
          if (idx < 0) idx = 0;
          const v = Number(arr[idx]);
          if (Number.isFinite(v)) {
            cur.val = v;
            paintBox();
            return;
          }
        }
      } catch (_) {}
    }
    paintBox();
  }

  function applyVarFromEl(el) {
    if (!el) return;
    const item = el.closest ? (el.closest(".ew-ep-item, button, li, [role='button']") || el) : el;
    const spans = item.querySelectorAll ? item.querySelectorAll("span") : [];
    const nameTxt = spans.length ? spans[0].textContent : item.textContent;
    const unitTxt = spans.length > 1 ? spans[1].textContent : "";
    const def = resolveDef(nameTxt, unitTxt);
    if (!def) return;

    const changed = def.name !== cur.name || def.param !== cur.param;
    cur.name = def.name;
    cur.param = def.param;
    cur.unit = def.unit;
    cur.min = def.min;
    cur.max = def.max;
    cur.grad = def.grad;
    if (changed) {
      cur.val = null;
      cur.lastKey = "";
    }
    paintBox();
    fetchLiveVal(true);
  }

  function scanActiveItem() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return;
    const items = panel.querySelectorAll(".ew-ep-item, button, li");
    for (const el of items) {
      const cls = (el.className || "").toString();
      const bg = getComputedStyle(el).backgroundColor || "";
      if (el.getAttribute("aria-selected") === "true" || /\\bactive\\b|\\bselected\\b/i.test(cls) || bg.includes("2, 132, 199") || bg.includes("14, 165, 233")) {
        const spans = el.querySelectorAll("span");
        const n = (spans.length ? spans[0].textContent : el.textContent || "").trim();
        if (n && n.length <= 80 && !/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\))$/i.test(n)) {
          if (n !== cur.name) {
            applyVarFromEl(el);
          } else {
            paintBox();
          }
          return;
        }
      }
    }
    paintBox();
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    setTimeout(() => applyVarFromEl(ev.target), 20);
  }, true);

  setInterval(scanActiveItem, 250);
  setInterval(() => fetchLiveVal(false), 4000);
  setTimeout(() => {
    scanActiveItem();
    fetchLiveVal(true);
  }, 250);
})();
</script>
<!-- EW_BC_EXACT_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", block + "\n</body>", 1)
else:
    html = html + "\n" + block

p.write_text(html, encoding="utf-8")
print("Updated index.html with exact #ew-bc-var and #ew-bc-val sync.")
