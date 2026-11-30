from pathlib import Path
import re
import urllib.request

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_ECMWF_CBAR_UI_START -->", "<!-- EW_ECMWF_CBAR_UI_END -->"),
    ("<!-- EW_VERCEL_CBAR_CLONE_START -->", "<!-- EW_VERCEL_CBAR_CLONE_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

vercel_url = "https://ekenweather-5rgnntpfi-anilekentr.vercel.app/"
cbar_snippet = ""
try:
    req = urllib.request.Request(vercel_url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        remote_html = resp.read().decode("utf-8", errors="replace")
    m = re.search(r'(<div[^>]*id=["\']ew-exact-cbar-box["\'][^>]*>.*?</div>\s*</div>)', remote_html, re.S)
    if m:
        cbar_snippet = m.group(1)
        print("Fetched #ew-exact-cbar-box markup from Vercel.")
    else:
        print("Could not extract static #ew-exact-cbar-box from Vercel HTML; using dynamic runtime sync.")
except Exception as ex:
    print("Remote fetch note:", ex)

clone_block = """<!-- EW_VERCEL_CBAR_CLONE_START -->
<script>
(function () {
  if (window.__ewVercelCbarClone) return;
  window.__ewVercelCbarClone = true;

  const VERCEL_ORIGIN = "https://ekenweather-5rgnntpfi-anilekentr.vercel.app";

  // Degisken bazli dinamik skala ve renk profilleri (her degisken kendi araligina ve gradyanina gore renklenir)
  const VAR_PROFILES = [
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", unit: "cm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #07192f 0%, #0369a1 25%, #0ea5e9 50%, #7dd3fc 75%, #ffffff 100%)",
      stops: [[0,[7,25,47]],[0.25,[3,105,161]],[0.5,[14,165,233]],[0.75,[125,211,252]],[1,[255,255,255]]] },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", unit: "m", min: 0, max: 2,
      grad: "linear-gradient(90deg, #07192f 0%, #0284c7 35%, #38bdf8 70%, #e0f2fe 100%)",
      stops: [[0,[7,25,47]],[0.35,[2,132,199]],[0.7,[56,189,248]],[1,[224,242,254]]] },
    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", unit: "mm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 28%, #06b6d4 55%, #22c55e 80%, #eab308 100%)",
      stops: [[0,[9,21,38]],[0.28,[2,132,199]],[0.55,[6,182,212]],[0.8,[34,197,94]],[1,[234,179,8]]] },
    { re: /sa[ğg]anak|showers/i, param: "showers", unit: "mm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 30%, #38bdf8 58%, #a855f7 82%, #ef4444 100%)",
      stops: [[0,[9,21,38]],[0.3,[2,132,199]],[0.58,[56,189,248]],[0.82,[168,85,247]],[1,[239,68,68]]] },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", unit: "mm", min: 0, max: 30,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 25%, #06b6d4 52%, #22c55e 78%, #f59e0b 92%, #dc2626 100%)",
      stops: [[0,[9,21,38]],[0.25,[2,132,199]],[0.52,[6,182,212]],[0.78,[34,197,94]],[1,[220,38,38]]] },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", unit: "mm", min: 0, max: 10,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 35%, #10b981 70%, #eab308 100%)",
      stops: [[0,[15,23,42]],[0.35,[2,132,199]],[0.7,[16,185,129]],[1,[234,179,8]]] },

    { re: /180\\s*m.*r[üu]zgar/i, param: "wind_speed_180m", unit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /120\\s*m.*r[üu]zgar/i, param: "wind_speed_120m", unit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /80\\s*m.*r[üu]zgar/i,  param: "wind_speed_80m",  unit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /hamle|gust/i,           param: "wind_gusts_10m",  unit: "km/s", min: 0, max: 120,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /r[üu]zgar|wind/i,       param: "wind_speed_10m",  unit: "km/s", min: 0, max: 80,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },

    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", unit: "hPa", min: 980, max: 1040,
      grad: "linear-gradient(90deg, #6d28d9 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)",
      stops: [[0,[109,40,217]],[0.25,[37,99,235]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[234,179,8]]] },
    { re: /nem|humidity/i,       param: "relative_humidity_2m", unit: "%", min: 0, max: 100,
      grad: "linear-gradient(90deg, #b45309 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)",
      stops: [[0,[180,83,9]],[0.25,[234,179,8]],[0.5,[34,197,94]],[0.75,[6,182,212]],[1,[37,99,235]]] },
    { re: /bulut|cloud/i,         param: "cloud_cover",     unit: "%", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)",
      stops: [[0,[15,23,42]],[0.35,[51,65,85]],[0.65,[100,116,139]],[1,[226,232,240]]] },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", unit: "W/m²", min: 0, max: 1000,
      grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)",
      stops: [[0,[15,23,42]],[0.25,[29,78,216]],[0.6,[234,179,8]],[0.82,[249,115,22]],[1,[220,38,38]]] },
    { re: /toprak|soil/i,         param: "soil_temperature_0_to_7cm", unit: "°C", min: -5, max: 40,
      grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)",
      stops: [[0,[30,27,75]],[0.25,[37,99,235]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[234,179,8]]] },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, param: "temperature_2m", unit: "°C", min: -10, max: 40,
      grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)",
      stops: [[0,[30,27,75]],[0.2,[37,99,235]],[0.4,[6,182,212]],[0.58,[34,197,94]],[0.78,[234,179,8]],[1,[220,38,38]]] }
  ];

  const st = {
    name: null,
    unit: null,
    param: null,
    min: 0,
    max: 25,
    grad: null,
    stops: null,
    val: null,
    lat: 40.3110,
    lon: 27.1582,
    sig: "",
    busy: false
  };

  function pickProfile(el) {
    if (!el) return null;
    const item = el.closest ? (el.closest(".ew-ep-item, button, li, [role='button']") || el) : el;
    const spans = item.querySelectorAll ? Array.from(item.querySelectorAll("span")).filter(s => s.children.length === 0 && (s.textContent || "").trim()) : [];
    const name = (spans.length ? spans[0].textContent : item.textContent || "").replace(/\\s+/g, " ").trim();
    const unit = (spans.length > 1 ? spans[spans.length - 1].textContent : "").replace(/\\s+/g, " ").trim();
    if (!name || name.length > 90) return null;
    if (/^(Sıcaklık|Yağış & Kar|Rüzgar|Basınç & Nem|Bulut & Konveksiyon|Radyasyon|Toprak Katmanları|Basınç Seviyeleri \(hPa\)|ECMWF DEĞİŞKENLER|Türkçe veya kod ara)$/i.test(name)) {
      return null;
    }
    for (const pr of VAR_PROFILES) {
      if (pr.re.test(name)) {
        return {
          name,
          unit: (unit && !/^(Birim|—|-)$/i.test(unit)) ? unit : pr.unit,
          param: pr.param,
          min: pr.min,
          max: pr.max,
          grad: pr.grad,
          stops: pr.stops
        };
      }
    }
    return null;
  }

  function interpRgb(stops, ratio) {
    const r = Math.max(0, Math.min(1, ratio));
    const list = Array.isArray(stops) && stops.length >= 2 ? stops : [[0,[2,132,199]],[0.5,[6,182,212]],[1,[34,197,94]]];
    for (let i = 0; i < list.length - 1; i++) {
      const [p0, c0] = list[i];
      const [p1, c1] = list[i + 1];
      if (r >= p0 && r <= p1) {
        const t = p1 === p0 ? 0 : (r - p0) / (p1 - p0);
        const rgb = c0.map((ch, idx) => Math.round(ch + (c1[idx] - ch) * t));
        return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
      }
    }
    const last = list[list.length - 1][1];
    return `rgb(${last[0]}, ${last[1]}, ${last[2]})`;
  }

  function fmtTick(n) {
    if (!Number.isFinite(n)) return "0";
    const s = n.toFixed(1).replace(/\\.0$/, "");
    return s;
  }

  function fmtVal(v) {
    if (typeof v !== "number" || !Number.isFinite(v)) return "0.00";
    return v.toFixed(2);
  }

  function readLatLon() {
    const txt = document.body.innerText || "";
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

  function syncCbar() {
    if (!st.name || st.busy) return;
    const box = document.getElementById("ew-exact-cbar-box");
    if (!box) return;

    st.busy = true;
    try {
      const varEl = document.getElementById("ew-bc-var");
      const wantVar = `${st.name} · Birim: ${st.unit}`;
      if (varEl && varEl.textContent !== wantVar) varEl.textContent = wantVar;

      const valEl = document.getElementById("ew-bc-val");
      const wantVal = `${fmtVal(st.val)} ${st.unit}`;
      if (valEl && valEl.textContent !== wantVal) valEl.textContent = wantVal;

      const gradEl = document.getElementById("ew-bc-grad");
      if (gradEl && st.grad) {
        gradEl.style.setProperty("background", st.grad, "important");
      }

      const ratio = (typeof st.val === "number" && Number.isFinite(st.val) && st.max > st.min)
        ? (st.val - st.min) / (st.max - st.min)
        : 0;
      const activeRgb = interpRgb(st.stops, ratio);
      if (valEl) valEl.style.setProperty("color", activeRgb, "important");

      const ticks = [0, 0.25, 0.5, 0.75, 1].map((k, idx) => {
        const raw = st.min + (st.max - st.min) * k;
        const t = fmtTick(raw);
        return (idx === 0 || idx === 4) ? `${t} ${st.unit}` : t;
      });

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
      st.busy = false;
    }
  }

  async function fetchLive(force) {
    if (!st.param) return;
    readLatLon();
    const k = `${st.param}|${st.lat.toFixed(3)}|${st.lon.toFixed(3)}`;
    if (!force && k === st.sig && typeof st.val === "number") {
      syncCbar();
      return;
    }
    st.sig = k;

    const urls = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of urls) {
      try {
        const res = await fetch(url);
        if (!res.ok) continue;
        const data = await res.json();
        const hourly = data && data.hourly;
        const arr = hourly && hourly[st.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const hourTag = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(hourTag));
          if (idx < 0) idx = 0;
          const v = Number(arr[idx]);
          if (Number.isFinite(v)) {
            st.val = v;
            syncCbar();
            return;
          }
        }
      } catch (_) {}
    }
    syncCbar();
  }

  function setProfile(pr) {
    if (!pr) return;
    const changed = pr.name !== st.name || pr.unit !== st.unit || pr.param !== st.param;
    st.name = pr.name;
    st.unit = pr.unit;
    st.param = pr.param;
    st.min = pr.min;
    st.max = pr.max;
    st.grad = pr.grad;
    st.stops = pr.stops;
    if (changed) {
      st.val = null;
      st.sig = "";
    }
    syncCbar();
    fetchLive(true);
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const pr = pickProfile(ev.target);
    if (pr) {
      setProfile(pr);
      setTimeout(() => setProfile(pr), 90);
    }
  }, true);

  setInterval(() => {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (panel) {
      for (const el of panel.querySelectorAll(".ew-ep-item, button, li")) {
        const cls = (el.className || "").toString();
        const bg = getComputedStyle(el).backgroundColor || "";
        if (el.getAttribute("aria-selected") === "true" || /\\bactive\\b|\\bselected\\b/i.test(cls) || bg.includes("2, 132, 199") || bg.includes("14, 165, 233")) {
          const pr = pickProfile(el);
          if (pr && (pr.name !== st.name || pr.unit !== st.unit)) {
            setProfile(pr);
          }
          break;
        }
      }
    }
    syncCbar();
  }, 140);

  setInterval(() => fetchLive(false), 5000);
})();
</script>
<!-- EW_VERCEL_CBAR_CLONE_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", clone_block + "\n</body>", 1)
else:
    html = html + "\n" + clone_block

p.write_text(html, encoding="utf-8")
print("Cloned dynamic CBAR & variable color profiles into index.html")
