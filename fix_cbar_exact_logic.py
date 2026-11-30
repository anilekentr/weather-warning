from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_BC_CHILDLIST_FIX_START -->", "<!-- EW_BC_CHILDLIST_FIX_END -->"),
    ("<!-- EW_CBAR_EXACT_LOGIC_START -->", "<!-- EW_CBAR_EXACT_LOGIC_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

logic_script = """<!-- EW_CBAR_EXACT_LOGIC_START -->
<script>
(function () {
  if (window.__ewCbarExactLogic) return;
  window.__ewCbarExactLogic = true;

  const MAP = [
    { re: /180\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_180m", defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /120\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_120m", defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /100\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_100m", defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /80\\s*m.*s[ıi]cakl[ıi]k/i,  param: "temperature_80m",  defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /hissedilen/i,              param: "apparent_temperature", defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /[çc]iy noktas[ıi]/i,         param: "dew_point_2m",     defUnit: "°C", min: -10, max: 30, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /s[ıi]cakl[ıi]k|temperature/i, param: "temperature_2m", defUnit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },

    { re: /180\\s*m.*r[üu]zgar/i,     param: "wind_speed_180m",  defUnit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /120\\s*m.*r[üu]zgar/i,     param: "wind_speed_120m",  defUnit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /80\\s*m.*r[üu]zgar/i,      param: "wind_speed_80m",   defUnit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /hamle|gust/i,              param: "wind_gusts_10m",   defUnit: "km/s", min: 0, max: 120, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", defUnit: "°", min: 0, max: 360, grad: "linear-gradient(90deg, #0284c7 0%, #22c55e 33%, #eab308 66%, #ef4444 100%)" },
    { re: /r[üu]zgar|wind/i,          param: "wind_speed_10m",   defUnit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },

    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", defUnit: "mm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #0369a1 28%, #06b6d4 56%, #22c55e 80%, #eab308 100%)" },
    { re: /sa[ğg]anak|showers/i,     param: "showers",          defUnit: "mm", min: 0, max: 25, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 30%, #38bdf8 60%, #a855f7 85%, #ef4444 100%)" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", defUnit: "cm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #38bdf8 35%, #bae6fd 70%, #ffffff 100%)" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", defUnit: "m", min: 0, max: 1.5, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 35%, #7dd3fc 70%, #ffffff 100%)" },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", defUnit: "mm", min: 0, max: 8, grad: "linear-gradient(90deg, #1e293b 0%, #06b6d4 40%, #22c55e 75%, #eab308 100%)" },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", defUnit: "mm", min: 0, max: 30, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 28%, #06b6d4 56%, #22c55e 80%, #dc2626 100%)" },

    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", defUnit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /nem|humidity/i,          param: "relative_humidity_2m", defUnit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)" },
    { re: /bulut|cloud/i,            param: "cloud_cover",      defUnit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)" },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", defUnit: "W/m²", min: 0, max: 1000, grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)" },
    { re: /toprak|soil/i,            param: "soil_temperature_0_to_7cm", defUnit: "°C", min: -5, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" }
  ];

  const state = {
    name: "2 m Hava Sıcaklığı",
    unit: "°C",
    param: "temperature_2m",
    min: -10,
    max: 40,
    grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)",
    value: null,
    lat: 40.8550,
    lon: 26.6300,
    lastSig: "",
    busy: false
  };

  function resolveFromNameAndUnit(rawName, rawUnit) {
    const cleanName = (rawName || "").replace(/\\s+/g, " ").trim();
    const cleanUnit = (rawUnit || "").replace(/\\s+/g, " ").trim();
    if (!cleanName || cleanName.length > 90) return null;
    if (/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\)|ECMWF DEĞİŞKENLER|Türkçe veya kod ara)$/i.test(cleanName)) {
      return null;
    }
    for (const m of MAP) {
      if (m.re.test(cleanName)) {
        return {
          name: cleanName,
          unit: (cleanUnit && !/^(Birim|—|-)$/i.test(cleanUnit)) ? cleanUnit : m.defUnit,
          param: m.param,
          min: m.min,
          max: m.max,
          grad: m.grad
        };
      }
    }
    return null;
  }

  function extractNameUnitFromItem(el) {
    if (!el) return null;
    const item = el.closest ? (el.closest(".ew-ep-item, button, li, [role='button'], div") || el) : el;
    const spans = item.querySelectorAll ? Array.from(item.querySelectorAll("span")).filter(s => s.children.length === 0 && (s.textContent || "").trim()) : [];
    if (spans.length >= 2) {
      return resolveFromNameAndUnit(spans[0].textContent, spans[spans.length - 1].textContent);
    }
    const txt = (item.textContent || "").replace(/\\s+/g, " ").trim();
    const match = txt.match(/^(.*?)\\s+(°C|mm|cm|m|km\\/s|hPa|%|W\\/m²|°)$/i);
    if (match) {
      return resolveFromNameAndUnit(match[1], match[2]);
    }
    return resolveFromNameAndUnit(txt, "");
  }

  function fmtNum(v) {
    if (typeof v !== "number" || !Number.isFinite(v)) return "—";
    if (Math.abs(v) >= 100) return v.toFixed(0);
    return v.toFixed(1).replace(/\\.0$/, "");
  }

  function colorFromRatio(ratio) {
    const r = Math.max(0, Math.min(1, ratio));
    const stops = [
      [0.00, [30, 27, 75]],
      [0.25, [37, 99, 235]],
      [0.50, [6, 182, 212]],
      [0.75, [34, 197, 94]],
      [1.00, [239, 68, 68]]
    ];
    for (let i = 0; i < stops.length - 1; i++) {
      const [p0, c0] = stops[i];
      const [p1, c1] = stops[i + 1];
      if (r >= p0 && r <= p1) {
        const t = p1 === p0 ? 0 : (r - p0) / (p1 - p0);
        const rgb = c0.map((ch, k) => Math.round(ch + (c1[k] - ch) * t));
        return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
      }
    }
    return "rgb(125, 211, 252)";
  }

  function readLatLon() {
    const meta = document.getElementById("ew-bc-meta");
    const box = document.getElementById("ew-exact-cbar-box");
    const src = ((meta && meta.textContent) || "") + " " + ((box && box.textContent) || "");
    const m = src.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const a = parseFloat(m[1]);
      const b = parseFloat(m[2]);
      if (Number.isFinite(a) && Number.isFinite(b)) {
        state.lat = a;
        state.lon = b;
      }
    }
  }

  function paintCbar() {
    if (state.busy) return;
    const box = document.getElementById("ew-exact-cbar-box");
    if (!box) return;

    state.busy = true;
    try {
      const varEl = document.getElementById("ew-bc-var");
      const wantVar = `${state.name} · Birim: ${state.unit}`;
      if (varEl && varEl.textContent !== wantVar) {
        varEl.textContent = wantVar;
      }

      const ratio = (typeof state.value === "number" && Number.isFinite(state.value) && state.max > state.min)
        ? (state.value - state.min) / (state.max - state.min)
        : 0.25;
      const accentColor = colorFromRatio(ratio);

      const valEl = document.getElementById("ew-bc-val");
      const wantVal = `Anlık: ${fmtNum(state.value)} ${state.unit}`;
      if (valEl) {
        if (valEl.textContent !== wantVal) valEl.textContent = wantVal;
        valEl.style.setProperty("color", accentColor, "important");
      }

      const gradEl = document.getElementById("ew-bc-grad");
      if (gradEl) {
        if (state.grad) gradEl.style.setProperty("background", state.grad, "important");
        gradEl.style.setProperty("box-shadow", `0 0 0 1px ${accentColor}, 0 0 12px ${accentColor}`, "important");
      }

      const ticks = [0, 0.25, 0.5, 0.75, 1].map(k => `${fmtNum(state.min + (state.max - state.min) * k)} ${state.unit}`);
      const leaves = Array.from(box.querySelectorAll("div, span")).filter(el =>
        el.children.length === 0 &&
        !["ew-bc-time", "ew-bc-val", "ew-bc-meta", "ew-bc-var", "ew-bc-grad"].includes(el.id)
      );
      if (leaves.length >= 5) {
        leaves.slice(-5).forEach((el, idx) => {
          if (el.textContent !== ticks[idx]) el.textContent = ticks[idx];
        });
      }
    } finally {
      state.busy = false;
    }
  }

  async function loadLiveValue(force) {
    readLatLon();
    const sig = `${state.param}|${state.lat.toFixed(3)}|${state.lon.toFixed(3)}`;
    if (!force && sig === state.lastSig && typeof state.value === "number") {
      paintCbar();
      return;
    }
    state.lastSig = sig;

    const urls = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(state.lat)}&longitude=${encodeURIComponent(state.lon)}&hourly=${encodeURIComponent(state.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(state.lat)}&longitude=${encodeURIComponent(state.lon)}&hourly=${encodeURIComponent(state.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of urls) {
      try {
        const r = await fetch(url);
        if (!r.ok) continue;
        const d = await r.json();
        const hourly = d && d.hourly;
        const arr = hourly && hourly[state.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const nowPrefix = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(nowPrefix));
          if (idx < 0) idx = 0;
          const num = Number(arr[idx]);
          if (Number.isFinite(num)) {
            state.value = num;
            paintCbar();
            return;
          }
        }
      } catch (_) {}
    }
    paintCbar();
  }

  function applyResolved(next) {
    if (!next) return;
    const changed = next.name !== state.name || next.unit !== state.unit || next.param !== state.param;
    state.name = next.name;
    state.unit = next.unit;
    state.param = next.param;
    state.min = next.min;
    state.max = next.max;
    state.grad = next.grad;
    if (changed) {
      state.value = null;
      state.lastSig = "";
    }
    paintCbar();
    loadLiveValue(true);
  }

  function scanLeftPanel() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return;
    const items = panel.querySelectorAll(".ew-ep-item, button, li, [role='button'], div");
    for (const el of items) {
      if (el.children.length > 4) continue;
      const cls = (el.className || "").toString();
      const bg = getComputedStyle(el).backgroundColor || "";
      const active =
        el.getAttribute("aria-selected") === "true" ||
        /\\bactive\\b|\\bselected\\b/i.test(cls) ||
        bg.includes("2, 132, 199") ||
        bg.includes("14, 165, 233") ||
        bg.includes("37, 99, 235");
      if (!active) continue;
      const resolved = extractNameUnitFromItem(el);
      if (resolved && (resolved.name !== state.name || resolved.unit !== state.unit)) {
        applyResolved(resolved);
        return;
      }
    }
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const resolved = extractNameUnitFromItem(ev.target);
    if (resolved) {
      applyResolved(resolved);
      setTimeout(() => applyResolved(resolved), 80);
    }
  }, true);

  const obs = new MutationObserver(() => {
    if (!state.busy) {
      requestAnimationFrame(paintCbar);
    }
  });

  function watchBox() {
    const box = document.getElementById("ew-exact-cbar-box");
    if (box) obs.observe(box, { childList: true, characterData: true, subtree: true });
  }

  watchBox();
  setInterval(() => {
    watchBox();
    scanLeftPanel();
    paintCbar();
  }, 120);

  setInterval(() => loadLiveValue(false), 5000);
})();
</script>
<!-- EW_CBAR_EXACT_LOGIC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", logic_script + "\n</body>", 1)
else:
    html = html + "\n" + logic_script

p.write_text(html, encoding="utf-8")
print("Applied EW_CBAR_EXACT_LOGIC successfully.")
