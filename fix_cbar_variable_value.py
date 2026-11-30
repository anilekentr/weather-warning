from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

START = "<!-- EW_CBAR_VAR_VALUE_SYNC_START -->"
END = "<!-- EW_CBAR_VAR_VALUE_SYNC_END -->"

if START in html and END in html:
    html = html[:html.index(START)] + html[html.index(END) + len(END):]

script_block = """<!-- EW_CBAR_VAR_VALUE_SYNC_START -->
<script>
(function () {
  if (window.__ewCbarVarValueSync) return;
  window.__ewCbarVarValueSync = true;

  const CATALOG = [
    { re: /180\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_180m", unit: "°C", min: -10, max: 40 },
    { re: /120\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_120m", unit: "°C", min: -10, max: 40 },
    { re: /100\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_100m", unit: "°C", min: -10, max: 40 },
    { re: /80\\s*m.*s[ıi]cakl[ıi]k/i,  param: "temperature_80m",  unit: "°C", min: -10, max: 40 },
    { re: /hissedilen/i,              param: "apparent_temperature", unit: "°C", min: -10, max: 40 },
    { re: /[çc]iy noktas[ıi]/i,         param: "dew_point_2m",     unit: "°C", min: -10, max: 30 },
    { re: /2\\s*m.*s[ıi]cakl[ıi]k|s[ıi]cakl[ıi]k|temperature/i, param: "temperature_2m", unit: "°C", min: -10, max: 40 },

    { re: /180\\s*m.*r[üu]zgar/i,     param: "wind_speed_180m",  unit: "km/s", min: 0, max: 100 },
    { re: /120\\s*m.*r[üu]zgar/i,     param: "wind_speed_120m",  unit: "km/s", min: 0, max: 100 },
    { re: /80\\s*m.*r[üu]zgar/i,      param: "wind_speed_80m",   unit: "km/s", min: 0, max: 100 },
    { re: /hamle|gust/i,              param: "wind_gusts_10m",   unit: "km/s", min: 0, max: 120 },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", unit: "°", min: 0, max: 360 },
    { re: /r[üu]zgar|wind/i,          param: "wind_speed_10m",   unit: "km/s", min: 0, max: 80 },

    { re: /ya[ğg]mur/i,               param: "rain",             unit: "mm", min: 0, max: 40 },
    { re: /sa[ğg]anak/i,              param: "showers",          unit: "mm", min: 0, max: 40 },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b/i, param: "snowfall", unit: "cm", min: 0, max: 30 },
    { re: /kar derinli[ğg]i|\\bsd\\b/i, param: "snow_depth",    unit: "m",  min: 0, max: 2 },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 10 },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", unit: "mm", min: 0, max: 50 },

    { re: /deniz seviyesi.*bas[ıi]n[çc]|mslp/i, param: "pressure_msl", unit: "hPa", min: 980, max: 1040 },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", unit: "hPa", min: 980, max: 1040 },
    { re: /ba[ğg][ıi]l nem|nem|humidity/i, param: "relative_humidity_2m", unit: "%", min: 0, max: 100 },
    { re: /al[çc]ak bulut/i,          param: "cloud_cover_low",  unit: "%", min: 0, max: 100 },
    { re: /orta bulut/i,           param: "cloud_cover_mid",  unit: "%", min: 0, max: 100 },
    { re: /y[üu]ksek bulut/i,        param: "cloud_cover_high", unit: "%", min: 0, max: 100 },
    { re: /bulut|cloud/i,            param: "cloud_cover",      unit: "%", min: 0, max: 100 },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000 },
    { re: /toprak.*s[ıi]cakl[ıi]k|toprak|soil/i, param: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40 }
  ];

  const active = {
    name: "2 m Hava Sıcaklığı",
    param: "temperature_2m",
    unit: "°C",
    min: -10,
    max: 40,
    value: null,
    lat: 41.0082,
    lon: 28.9784,
    fetchSig: ""
  };

  function resolveVar(nameText, unitText) {
    const cleanName = (nameText || "").replace(/\\s+/g, " ").trim();
    const cleanUnit = (unitText || "").replace(/\\s+/g, " ").trim();
    for (const item of CATALOG) {
      if (item.re.test(cleanName)) {
        return {
          name: cleanName || item.param,
          param: item.param,
          unit: (cleanUnit && !/^(Birim|—|-)$/i.test(cleanUnit)) ? cleanUnit : item.unit,
          min: item.min,
          max: item.max
        };
      }
    }
    return {
      name: cleanName || "2 m Hava Sıcaklığı",
      param: "temperature_2m",
      unit: (cleanUnit && !/^(Birim|—|-)$/i.test(cleanUnit)) ? cleanUnit : "°C",
      min: -10,
      max: 40
    };
  }

  function extractLatLon() {
    const txt = document.body.innerText || "";
    const m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const lat = parseFloat(m[1]);
      const lon = parseFloat(m[2]);
      if (Number.isFinite(lat) && Number.isFinite(lon)) {
        active.lat = lat;
        active.lon = lon;
      }
    }
  }

  function formatNum(v) {
    if (!Number.isFinite(v)) return "—";
    if (Math.abs(v) >= 100) return v.toFixed(0);
    return v.toFixed(1).replace(/\\.0$/, "");
  }

  function renderCbar() {
    const cbar =
      document.getElementById("ew-exact-cbar-box") ||
      document.getElementById("ew-restored-cbar") ||
      document.getElementById("ew-cbar");
    if (!cbar) return;

    const valFormatted = typeof active.value === "number" && Number.isFinite(active.value)
      ? `${formatNum(active.value)} ${active.unit}`
      : `— ${active.unit}`;

    const ticks = [0, 0.25, 0.5, 0.75, 1].map(ratio => {
      const n = active.min + (active.max - active.min) * ratio;
      return `${formatNum(n)} ${active.unit}`;
    });

    const walker = document.createTreeWalker(cbar, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const t = (node.nodeValue || "").trim();
      if (!t) continue;

      if (/^Anlık\\s*:/i.test(t)) {
        const nextStr = `Anlık: ${valFormatted}`;
        if (node.nodeValue !== nextStr) node.nodeValue = nextStr;
      } else if (/Birim\\s*:/i.test(t) || /(Hava Sıcaklığı|Hissedilen|Çiy Noktası|Yükseklik Sıcaklığı|Rüzgar|Toplam Yağış|Yağmur|Sağanak|Kar Yağışı|Kar Derinliği|Basınç|Nem|Bulut|Radyasyon|Toprak)/i.test(t)) {
        if (!/^(Anlık|Konum|Koordinat|Semt|Mahalle|Saat Aralığı|Geçerlilik)/i.test(t)) {
          const nextTitle = `${active.name} · Birim: ${active.unit}`;
          if (node.nodeValue !== nextTitle) node.nodeValue = nextTitle;
        }
      }
    }

    cbar.querySelectorAll("*").forEach(el => {
      if (el.children.length === 0) {
        const txt = (el.textContent || "").trim();
        if (/^Anlık\\s*:/i.test(txt)) {
          const nextVal = `Anlık: ${valFormatted}`;
          if (el.textContent !== nextVal) el.textContent = nextVal;
        } else if (/^-?\\d+(?:\\.\\d+)?\\s*(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²|°)$/i.test(txt)) {
          const sibs = el.parentElement ? Array.from(el.parentElement.children) : [];
          const idx = sibs.indexOf(el);
          if (idx >= 0 && idx < ticks.length && el.textContent !== ticks[idx]) {
            el.textContent = ticks[idx];
          }
        }
      }
    });
  }

  async function fetchVariableValue(force) {
    extractLatLon();
    const sig = `${active.param}|${active.lat.toFixed(3)}|${active.lon.toFixed(3)}`;
    if (!force && sig === active.fetchSig && typeof active.value === "number") {
      renderCbar();
      return;
    }
    active.fetchSig = sig;

    const endpoints = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(active.lat)}&longitude=${encodeURIComponent(active.lon)}&hourly=${encodeURIComponent(active.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(active.lat)}&longitude=${encodeURIComponent(active.lon)}&hourly=${encodeURIComponent(active.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of endpoints) {
      try {
        const resp = await fetch(url);
        if (!resp.ok) continue;
        const json = await resp.json();
        const hourly = json && json.hourly;
        const arr = hourly && hourly[active.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const nowKey = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(nowKey));
          if (idx < 0) idx = 0;
          const num = Number(arr[idx]);
          if (Number.isFinite(num)) {
            active.value = num;
            renderCbar();
            return;
          }
        }
      } catch (_) {}
    }
    renderCbar();
  }

  function applySelection(nameText, unitText) {
    const resolved = resolveVar(nameText, unitText);
    const changed = resolved.name !== active.name || resolved.param !== active.param;
    active.name = resolved.name;
    active.param = resolved.param;
    active.unit = resolved.unit;
    active.min = resolved.min;
    active.max = resolved.max;
    if (changed) {
      active.value = null;
      active.fetchSig = "";
    }
    renderCbar();
    fetchVariableValue(true);
  }

  function inspectActiveLeftItem() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return;
    const items = panel.querySelectorAll(".ew-ep-item, button, li");
    for (const el of items) {
      const cls = (el.className || "").toString();
      const bg = getComputedStyle(el).backgroundColor || "";
      if (el.getAttribute("aria-selected") === "true" || /\\bactive\\b|\\bselected\\b/i.test(cls) || bg.includes("2, 132, 199") || bg.includes("14, 165, 233")) {
        const spans = el.querySelectorAll("span");
        const n = spans.length ? spans[0].textContent : el.textContent;
        const u = spans.length > 1 ? spans[1].textContent : "";
        const clean = (n || "").trim();
        if (clean && clean.length <= 80 && !/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\))$/i.test(clean)) {
          if (clean !== active.name) {
            applySelection(clean, u);
          } else {
            renderCbar();
          }
          return;
        }
      }
    }
    renderCbar();
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const item = ev.target.closest(".ew-ep-item, button, li");
    if (!item) return;
    const spans = item.querySelectorAll("span");
    const n = spans.length ? spans[0].textContent : item.textContent;
    const u = spans.length > 1 ? spans[1].textContent : "";
    const clean = (n || "").trim();
    if (!clean || clean.length > 80) return;
    if (/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\))$/i.test(clean)) return;

    setTimeout(() => applySelection(clean, u), 30);
  }, true);

  setInterval(inspectActiveLeftItem, 400);
  setInterval(() => fetchVariableValue(false), 5000);
  setTimeout(() => {
    inspectActiveLeftItem();
    fetchVariableValue(true);
  }, 300);
})();
</script>
<!-- EW_CBAR_VAR_VALUE_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", script_block + "\n</body>", 1)
else:
    html = html + "\n" + script_block

p.write_text(html, encoding="utf-8")
print("Updated index.html with CBAR variable value sync.")
