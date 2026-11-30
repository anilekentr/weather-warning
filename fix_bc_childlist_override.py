from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_BC_FINAL_START -->", "<!-- EW_BC_FINAL_END -->"),
    ("<!-- EW_BC_CHILDLIST_FIX_START -->", "<!-- EW_BC_CHILDLIST_FIX_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

fix_js = """<!-- EW_BC_CHILDLIST_FIX_START -->
<script>
(function () {
  if (window.__ewBcChildlistFix) return;
  window.__ewBcChildlistFix = true;

  const VAR_DEFS = [
    { re: /180\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_180m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /120\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_120m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /100\\s*m.*s[ıi]cakl[ıi]k/i, param: "temperature_100m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /80\\s*m.*s[ıi]cakl[ıi]k/i,  param: "temperature_80m",  unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /hissedilen/i,              param: "apparent_temperature", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },
    { re: /[çc]iy noktas[ıi]/i,         param: "dew_point_2m",     unit: "°C", min: -10, max: 30, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /s[ıi]cakl[ıi]k|temperature/i, param: "temperature_2m", unit: "°C", min: -10, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)" },

    { re: /180\\s*m.*r[üu]zgar/i,     param: "wind_speed_180m",  unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /120\\s*m.*r[üu]zgar/i,     param: "wind_speed_120m",  unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /80\\s*m.*r[üu]zgar/i,      param: "wind_speed_80m",   unit: "km/s", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /hamle|gust/i,              param: "wind_gusts_10m",   unit: "km/s", min: 0, max: 120, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", unit: "°", min: 0, max: 360, grad: "linear-gradient(90deg, #0284c7 0%, #22c55e 33%, #eab308 66%, #ef4444 100%)" },
    { re: /r[üu]zgar|wind/i,          param: "wind_speed_10m",   unit: "km/s", min: 0, max: 80, grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #ef4444 100%)" },

    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", unit: "mm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #0369a1 28%, #06b6d4 56%, #22c55e 80%, #eab308 100%)" },
    { re: /sa[ğg]anak|showers/i,     param: "showers",          unit: "mm", min: 0, max: 25, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 30%, #38bdf8 60%, #a855f7 85%, #ef4444 100%)" },
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", unit: "cm", min: 0, max: 20, grad: "linear-gradient(90deg, #0b132b 0%, #38bdf8 35%, #bae6fd 70%, #ffffff 100%)" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", unit: "m", min: 0, max: 1.5, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 35%, #7dd3fc 70%, #ffffff 100%)" },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 8, grad: "linear-gradient(90deg, #1e293b 0%, #06b6d4 40%, #22c55e 75%, #eab308 100%)" },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", unit: "mm", min: 0, max: 30, grad: "linear-gradient(90deg, #0b132b 0%, #0284c7 28%, #06b6d4 56%, #22c55e 80%, #dc2626 100%)" },

    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", unit: "hPa", min: 980, max: 1040, grad: "linear-gradient(90deg, #7c3aed 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" },
    { re: /nem|humidity/i,          param: "relative_humidity_2m", unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #9a3412 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)" },
    { re: /bulut|cloud/i,            param: "cloud_cover",      unit: "%", min: 0, max: 100, grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)" },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000, grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)" },
    { re: /toprak|soil/i,            param: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40, grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)" }
  ];

  const cur = {
    name: null,
    param: null,
    unit: null,
    min: null,
    max: null,
    grad: null,
    value: null,
    lat: 40.8550,
    lon: 26.6300,
    sig: "",
    busy: false
  };

  function findDef(nameText, unitText) {
    const n = (nameText || "").replace(/\\s+/g, " ").trim();
    const u = (unitText || "").replace(/\\s+/g, " ").trim();
    if (!n || n.length > 85) return null;
    if (/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\)|ECMWF DEĞİŞKENLER|Türkçe veya kod ara)$/i.test(n)) {
      return null;
    }
    for (const d of VAR_DEFS) {
      if (d.re.test(n)) {
        return {
          name: n,
          param: d.param,
          unit: (u && !/^(Birim|—|-)$/i.test(u)) ? u : d.unit,
          min: d.min,
          max: d.max,
          grad: d.grad
        };
      }
    }
    return null;
  }

  function fmt(v) {
    if (typeof v !== "number" || !Number.isFinite(v)) return "—";
    if (Math.abs(v) >= 100) return v.toFixed(0);
    return v.toFixed(1).replace(/\\.0$/, "");
  }

  function readCoords() {
    const meta = document.getElementById("ew-bc-meta");
    const box = document.getElementById("ew-exact-cbar-box");
    const s = ((meta && meta.textContent) || "") + " " + ((box && box.textContent) || "");
    const m = s.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      const a = parseFloat(m[1]);
      const b = parseFloat(m[2]);
      if (Number.isFinite(a) && Number.isFinite(b)) {
        cur.lat = a;
        cur.lon = b;
      }
    }
  }

  function enforceCbar() {
    if (!cur.name || !cur.param || cur.busy) return;
    const box = document.getElementById("ew-exact-cbar-box");
    if (!box) return;

    cur.busy = true;
    try {
      const wantVar = `${cur.name} · Birim: ${cur.unit}`;
      const varEl = document.getElementById("ew-bc-var");
      if (varEl && varEl.textContent !== wantVar) {
        varEl.textContent = wantVar;
      }

      const wantVal = `Anlık: ${fmt(cur.value)} ${cur.unit}`;
      const valEl = document.getElementById("ew-bc-val");
      if (valEl && valEl.textContent !== wantVal) {
        valEl.textContent = wantVal;
      }

      const gradEl = document.getElementById("ew-bc-grad");
      if (gradEl && cur.grad) {
        gradEl.style.setProperty("background", cur.grad, "important");
      }

      const ticks = [0, 0.25, 0.5, 0.75, 1].map(k => `${fmt(cur.min + (cur.max - cur.min) * k)} ${cur.unit}`);
      const leaves = Array.from(box.querySelectorAll("div, span")).filter(el =>
        el.children.length === 0 &&
        !["ew-bc-time", "ew-bc-val", "ew-bc-meta", "ew-bc-var", "ew-bc-grad"].includes(el.id)
      );
      if (leaves.length >= 5) {
        const tail = leaves.slice(-5);
        tail.forEach((el, i) => {
          if (el.textContent !== ticks[i]) el.textContent = ticks[i];
        });
      }
    } finally {
      cur.busy = false;
    }
  }

  async function fetchLive(force) {
    if (!cur.param) return;
    readCoords();
    const k = `${cur.param}|${cur.lat.toFixed(3)}|${cur.lon.toFixed(3)}`;
    if (!force && k === cur.sig && typeof cur.value === "number") {
      enforceCbar();
      return;
    }
    cur.sig = k;

    const urls = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(cur.lat)}&longitude=${encodeURIComponent(cur.lon)}&hourly=${encodeURIComponent(cur.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(cur.lat)}&longitude=${encodeURIComponent(cur.lon)}&hourly=${encodeURIComponent(cur.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of urls) {
      try {
        const res = await fetch(url);
        if (!res.ok) continue;
        const json = await res.json();
        const hourly = json && json.hourly;
        const arr = hourly && hourly[cur.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const nowPrefix = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(nowPrefix));
          if (idx < 0) idx = 0;
          const v = Number(arr[idx]);
          if (Number.isFinite(v)) {
            cur.value = v;
            enforceCbar();
            return;
          }
        }
      } catch (_) {}
    }
    enforceCbar();
  }

  function activateFromElement(el) {
    if (!el) return;
    const item = el.closest ? (el.closest(".ew-ep-item, button, li, [role='button'], div") || el) : el;
    const spans = item.querySelectorAll ? item.querySelectorAll("span") : [];
    const nameTxt = spans.length ? spans[0].textContent : item.textContent;
    const unitTxt = spans.length > 1 ? spans[1].textContent : "";
    const def = findDef(nameTxt, unitTxt);
    if (!def) return;

    const isNew = def.name !== cur.name || def.param !== cur.param;
    cur.name = def.name;
    cur.param = def.param;
    cur.unit = def.unit;
    cur.min = def.min;
    cur.max = def.max;
    cur.grad = def.grad;
    if (isNew) {
      cur.value = null;
      cur.sig = "";
    }
    enforceCbar();
    fetchLive(true);
  }

  function checkActivePanelItem() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return;
    const els = panel.querySelectorAll("*");
    for (const el of els) {
      if (el.children.length > 3) continue;
      const cls = (el.className || "").toString();
      const bg = getComputedStyle(el).backgroundColor || "";
      const active =
        el.getAttribute("aria-selected") === "true" ||
        /\\bactive\\b|\\bselected\\b/i.test(cls) ||
        bg.includes("2, 132, 199") ||
        bg.includes("14, 165, 233") ||
        bg.includes("37, 99, 235");
      if (!active) continue;
      const spans = el.querySelectorAll("span");
      const n = (spans.length ? spans[0].textContent : el.textContent || "").trim();
      const u = (spans.length > 1 ? spans[1].textContent : "").trim();
      const def = findDef(n, u);
      if (def && (def.name !== cur.name || def.param !== cur.param)) {
        cur.name = def.name;
        cur.param = def.param;
        cur.unit = def.unit;
        cur.min = def.min;
        cur.max = def.max;
        cur.grad = def.grad;
        cur.value = null;
        cur.sig = "";
        enforceCbar();
        fetchLive(true);
        return;
      }
    }
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    setTimeout(() => activateFromElement(ev.target), 10);
    setTimeout(() => activateFromElement(ev.target), 90);
  }, true);

  const observer = new MutationObserver(() => {
    if (!cur.busy && cur.name) {
      requestAnimationFrame(enforceCbar);
    }
  });

  function attachObserver() {
    const box = document.getElementById("ew-exact-cbar-box");
    if (box) {
      observer.observe(box, { childList: true, characterData: true, subtree: true });
    }
  }

  attachObserver();
  setInterval(() => {
    attachObserver();
    checkActivePanelItem();
    enforceCbar();
  }, 120);

  setInterval(() => fetchLive(false), 5000);
})();
</script>
<!-- EW_BC_CHILDLIST_FIX_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", fix_js + "\n</body>", 1)
else:
    html = html + "\n" + fix_js

p.write_text(html, encoding="utf-8")
print("Applied EW_BC_CHILDLIST_FIX successfully.")
