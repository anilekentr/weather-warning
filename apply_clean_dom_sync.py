from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_VERCEL_CBAR_CLONE_START -->", "<!-- EW_VERCEL_CBAR_CLONE_END -->"),
    ("<!-- EW_CLEAN_DOM_SYNC_START -->", "<!-- EW_CLEAN_DOM_SYNC_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

clean_js = """<!-- EW_CLEAN_DOM_SYNC_START -->
<script>
(function () {
  if (window.__ewCleanDomSync) return;
  window.__ewCleanDomSync = true;

  const PROFILES = [
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", defUnit: "cm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #07192f 0%, #0369a1 25%, #0ea5e9 50%, #7dd3fc 75%, #ffffff 100%)",
      stops: [[0,[7,25,47]],[0.25,[3,105,161]],[0.5,[14,165,233]],[0.75,[125,211,252]],[1,[255,255,255]]] },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", defUnit: "m", min: 0, max: 2,
      grad: "linear-gradient(90deg, #07192f 0%, #0284c7 35%, #38bdf8 70%, #e0f2fe 100%)",
      stops: [[0,[7,25,47]],[0.35,[2,132,199]],[0.7,[56,189,248]],[1,[224,242,254]]] },
    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", defUnit: "mm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 28%, #06b6d4 55%, #22c55e 80%, #eab308 100%)",
      stops: [[0,[9,21,38]],[0.28,[2,132,199]],[0.55,[6,182,212]],[0.8,[34,197,94]],[1,[234,179,8]]] },
    { re: /sa[ğg]anak|showers/i, param: "showers", defUnit: "mm", min: 0, max: 25,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 30%, #38bdf8 58%, #a855f7 82%, #ef4444 100%)",
      stops: [[0,[9,21,38]],[0.3,[2,132,199]],[0.58,[56,189,248]],[0.82,[168,85,247]],[1,[239,68,68]]] },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", defUnit: "mm", min: 0, max: 30,
      grad: "linear-gradient(90deg, #091526 0%, #0284c7 25%, #06b6d4 52%, #22c55e 78%, #f59e0b 92%, #dc2626 100%)",
      stops: [[0,[9,21,38]],[0.25,[2,132,199]],[0.52,[6,182,212]],[0.78,[34,197,94]],[1,[220,38,38]]] },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", defUnit: "mm", min: 0, max: 10,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 35%, #10b981 70%, #eab308 100%)",
      stops: [[0,[15,23,42]],[0.35,[2,132,199]],[0.7,[16,185,129]],[1,[234,179,8]]] },

    { re: /180\\s*m.*r[üu]zgar/i, param: "wind_speed_180m", defUnit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /120\\s*m.*r[üu]zgar/i, param: "wind_speed_120m", defUnit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /80\\s*m.*r[üu]zgar/i,  param: "wind_speed_80m",  defUnit: "km/s", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /hamle|gust/i,           param: "wind_gusts_10m",  defUnit: "km/s", min: 0, max: 120,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", defUnit: "°", min: 0, max: 360,
      grad: "linear-gradient(90deg, #0284c7 0%, #22c55e 33%, #eab308 66%, #ef4444 100%)",
      stops: [[0,[2,132,199]],[0.33,[34,197,94]],[0.66,[234,179,8]],[1,[239,68,68]]] },
    { re: /r[üu]zgar|wind/i,       param: "wind_speed_10m",  defUnit: "km/s", min: 0, max: 80,
      grad: "linear-gradient(90deg, #0f172a 0%, #0284c7 25%, #06b6d4 50%, #22c55e 75%, #eab308 90%, #ef4444 100%)",
      stops: [[0,[15,23,42]],[0.25,[2,132,199]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[239,68,68]]] },

    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", defUnit: "hPa", min: 980, max: 1040,
      grad: "linear-gradient(90deg, #6d28d9 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)",
      stops: [[0,[109,40,217]],[0.25,[37,99,235]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[234,179,8]]] },
    { re: /nem|humidity/i,       param: "relative_humidity_2m", defUnit: "%", min: 0, max: 100,
      grad: "linear-gradient(90deg, #b45309 0%, #eab308 25%, #22c55e 50%, #06b6d4 75%, #2563eb 100%)",
      stops: [[0,[180,83,9]],[0.25,[234,179,8]],[0.5,[34,197,94]],[0.75,[6,182,212]],[1,[37,99,235]]] },
    { re: /bulut|cloud/i,         param: "cloud_cover",     defUnit: "%", min: 0, max: 100,
      grad: "linear-gradient(90deg, #0f172a 0%, #334155 35%, #64748b 65%, #e2e8f0 100%)",
      stops: [[0,[15,23,42]],[0.35,[51,65,85]],[0.65,[100,116,139]],[1,[226,232,240]]] },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", defUnit: "W/m²", min: 0, max: 1000,
      grad: "linear-gradient(90deg, #0f172a 0%, #1d4ed8 25%, #eab308 60%, #f97316 82%, #dc2626 100%)",
      stops: [[0,[15,23,42]],[0.25,[29,78,216]],[0.6,[234,179,8]],[0.82,[249,115,22]],[1,[220,38,38]]] },
    { re: /toprak|soil/i,         param: "soil_temperature_0_to_7cm", defUnit: "°C", min: -5, max: 40,
      grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 25%, #06b6d4 50%, #22c55e 75%, #eab308 100%)",
      stops: [[0,[30,27,75]],[0.25,[37,99,235]],[0.5,[6,182,212]],[0.75,[34,197,94]],[1,[234,179,8]]] },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, param: "temperature_2m", defUnit: "°C", min: -10, max: 40,
      grad: "linear-gradient(90deg, #1e1b4b 0%, #2563eb 20%, #06b6d4 40%, #22c55e 58%, #eab308 78%, #dc2626 100%)",
      stops: [[0,[30,27,75]],[0.2,[37,99,235]],[0.4,[6,182,212]],[0.58,[34,197,94]],[0.78,[234,179,8]],[1,[220,38,38]]] }
  ];

  const st = {
    name: null,
    unit: null,
    param: null,
    min: -10,
    max: 40,
    grad: null,
    stops: null,
    val: null,
    lat: 41.0082,
    lon: 28.9784,
    sig: "",
    busy: false
  };

  function makeProfile(name, unit) {
    const cleanName = (name || "").replace(/\\s+/g, " ").trim();
    const cleanUnit = (unit || "").replace(/\\s+/g, " ").trim();
    if (!cleanName || cleanName.length > 90) return null;
    for (const pr of PROFILES) {
      if (pr.re.test(cleanName)) {
        return {
          name: cleanName,
          unit: cleanUnit || pr.defUnit,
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

  function profileFromElement(el) {
    if (!el) return null;
    const row = el.closest ? (el.closest(".ew-ep-item, button, li, [role='button']") || el.parentElement || el) : el;
    const unitEl = row.querySelector ? row.querySelector(".ew-ep-unit") : null;
    if (unitEl) {
      const unitTxt = (unitEl.textContent || "").trim();
      const nonUnitLeaves = Array.from(row.querySelectorAll("*")).filter(n =>
        n !== unitEl && !unitEl.contains(n) && n.children.length === 0 && (n.textContent || "").trim()
      );
      if (nonUnitLeaves.length > 0) {
        return makeProfile(nonUnitLeaves[0].textContent, unitTxt);
      }
    }
    const leaves = row.querySelectorAll ? Array.from(row.querySelectorAll("*")).filter(n => n.children.length === 0 && (n.textContent || "").trim()) : [];
    if (leaves.length >= 2) {
      return makeProfile(leaves[0].textContent, leaves[1].textContent);
    }
    return null;
  }

  function profileFromConfirmedBadge() {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel) return null;
    const leaves = Array.from(panel.querySelectorAll("*")).filter(n => n.children.length === 0);
    const badge = leaves.find(n => /^Teyitli ECMWF\s*\(/i.test((n.textContent || "").trim()));
    if (!badge) return null;
    const m = badge.textContent.match(/Teyitli ECMWF\s*\(([^)]+)\)/i);
    if (!m) return null;
    const code = m[1].trim();
    const matched = PROFILES.find(pr => pr.param === code);
    if (!matched) return null;

    // Sol listede .ew-ep-unit yanindaki ad varsa onu koru
    for (const uEl of panel.querySelectorAll(".ew-ep-unit")) {
      const parent = uEl.parentElement;
      if (!parent) continue;
      const firstLeaf = Array.from(parent.querySelectorAll("*")).find(n => n !== uEl && n.children.length === 0 && (n.textContent || "").trim());
      if (firstLeaf) {
        const candidate = makeProfile(firstLeaf.textContent, uEl.textContent);
        if (candidate && candidate.param === code) return candidate;
      }
    }
    return makeProfile(code, matched.defUnit);
  }

  function interpColor(stops, ratio) {
    const r = Math.max(0, Math.min(1, ratio));
    const list = Array.isArray(stops) && stops.length >= 2 ? stops : [[0,[37,99,235]],[0.5,[6,182,212]],[1,[239,68,68]]];
    for (let i = 0; i < list.length - 1; i++) {
      const [p0, c0] = list[i];
      const [p1, c1] = list[i + 1];
      if (r >= p0 && r <= p1) {
        const t = p1 === p0 ? 0 : (r - p0) / (p1 - p0);
        const rgb = c0.map((ch, k) => Math.round(ch + (c1[k] - ch) * t));
        return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
      }
    }
    const last = list[list.length - 1][1];
    return `rgb(${last[0]}, ${last[1]}, ${last[2]})`;
  }

  function fmtTick(n) {
    if (!Number.isFinite(n)) return "0";
    return n.toFixed(1).replace(/\\.0$/, "");
  }

  function fmtVal(v) {
    if (typeof v !== "number" || !Number.isFinite(v)) return "0.00";
    return v.toFixed(2);
  }

  function readMetaCoords() {
    const meta = document.getElementById("ew-bc-meta");
    const txt = (meta && meta.textContent) || document.body.innerText || "";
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

  function applyCbarState() {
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
      const col = interpColor(st.stops, ratio);
      if (valEl) valEl.style.setProperty("color", col, "important");

      const ticksBox = document.getElementById("ew-bc-ticks");
      const tickSpans = ticksBox ? Array.from(ticksBox.querySelectorAll("span")) : [];
      const labels = [0, 0.25, 0.5, 0.75, 1].map((k, idx) => {
        const raw = st.min + (st.max - st.min) * k;
        const txt = fmtTick(raw);
        return (idx === 0 || idx === 4) ? `${txt} ${st.unit}` : txt;
      });
      if (tickSpans.length >= 5) {
        tickSpans.slice(0, 5).forEach((sp, i) => {
          if (sp.textContent !== labels[i]) sp.textContent = labels[i];
        });
      }
    } finally {
      st.busy = false;
    }
  }

  async function fetchCurrentVal(force) {
    if (!st.param) return;
    readMetaCoords();
    const key = `${st.param}|${st.lat.toFixed(4)}|${st.lon.toFixed(4)}`;
    if (!force && key === st.sig && typeof st.val === "number") {
      applyCbarState();
      return;
    }
    st.sig = key;

    const endpoints = [
      `https://api.open-meteo.com/v1/ecmwf?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.param)}&timezone=auto&forecast_days=2`,
      `https://api.open-meteo.com/v1/forecast?latitude=${encodeURIComponent(st.lat)}&longitude=${encodeURIComponent(st.lon)}&hourly=${encodeURIComponent(st.param)}&timezone=auto&forecast_days=2`
    ];

    for (const url of endpoints) {
      try {
        const res = await fetch(url);
        if (!res.ok) continue;
        const data = await res.json();
        const hourly = data && data.hourly;
        const arr = hourly && hourly[st.param];
        const times = (hourly && hourly.time) || [];
        if (Array.isArray(arr) && arr.length > 0) {
          const hourPrefix = new Date().toISOString().slice(0, 13);
          let idx = times.findIndex(t => typeof t === "string" && t.startsWith(hourPrefix));
          if (idx < 0) idx = 0;
          const v = Number(arr[idx]);
          if (Number.isFinite(v)) {
            st.val = v;
            applyCbarState();
            return;
          }
        }
      } catch (_) {}
    }
    applyCbarState();
  }

  function activateProfile(pr) {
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
    applyCbarState();
    fetchCurrentVal(true);
  }

  document.addEventListener("click", function (ev) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !panel.contains(ev.target)) return;
    const pr = profileFromElement(ev.target);
    if (pr) {
      activateProfile(pr);
      setTimeout(() => {
        const confirmed = profileFromConfirmedBadge() || pr;
        activateProfile(confirmed);
      }, 120);
    }
  }, true);

  setInterval(() => {
    const badgePr = profileFromConfirmedBadge();
    if (badgePr && (badgePr.name !== st.name || badgePr.unit !== st.unit || badgePr.param !== st.param)) {
      activateProfile(badgePr);
    }
    applyCbarState();
  }, 150);

  setInterval(() => fetchCurrentVal(false), 5000);
})();
</script>
<!-- EW_CLEAN_DOM_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", clean_js + "\n</body>", 1)
else:
    html = html + "\n" + clean_js

p.write_text(html, encoding="utf-8")
print("Applied EW_CLEAN_DOM_SYNC successfully.")
