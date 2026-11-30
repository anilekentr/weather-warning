from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_SELECT_CBAR_START -->", "<!-- EW_SELECT_CBAR_END -->"),
    ("<!-- EW_FREEZE_FREE_SYNC_START -->", "<!-- EW_FREEZE_FREE_SYNC_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

script_code = """<!-- EW_FREEZE_FREE_SYNC_START -->
<script>
(function () {
  if (window.__ewFreezeFreeSync) return;
  window.__ewFreezeFreeSync = true;

  const SPECS = [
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

  function pickRow(target) {
    const panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !target || !panel.contains(target)) return null;
    let node = target;
    for (let i = 0; i < 5 && node && node !== panel; i++) {
      const uEl = node.querySelector && node.querySelector(".ew-ep-unit");
      if (uEl) {
        const unit = (uEl.textContent || "").trim();
        const nameEl = Array.from(node.querySelectorAll("*")).find(n => n !== uEl && !uEl.contains(n) && n.children.length === 0 && (n.textContent || "").trim());
        const name = nameEl ? nameEl.textContent.replace(/\\s+/g, " ").trim() : "";
        if (name) {
          for (const sp of SPECS) {
            if (sp.re.test(name)) {
              return { name, unit: unit || sp.defUnit, param: sp.param, min: sp.min, max: sp.max, grad: sp.grad, stops: sp.stops };
            }
          }
        }
      }
      node = node.parentElement;
    }
    return null;
  }

  function interp(stops, r) {
    const t = Math.max(0, Math.min(1, r));
    for (let i = 0; i < stops.length - 1; i++) {
      const [p0, c0] = stops[i];
      const [p1, c1] = stops[i + 1];
      if (t >= p0 && t <= p1) {
        const k = p1 === p0 ? 0 : (t - p0) / (p1 - p0);
        const rgb = c0.map((ch, idx) => Math.round(ch + (c1[idx] - ch) * k));
        return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
      }
    }
    const last = stops[stops.length - 1][1];
    return `rgb(${last[0]}, ${last[1]}, ${last[2]})`;
  }

  function fmtT(n) {
    return n.toFixed(1).replace(/\\.0$/, "");
  }

  function updateOnce(sel, val) {
    const varEl = document.getElementById("ew-bc-var");
    if (varEl) varEl.textContent = `${sel.name} · Birim: ${sel.unit}`;

    const valEl = document.getElementById("ew-bc-val");
    if (valEl) {
      valEl.textContent = (typeof val === "number" && Number.isFinite(val)) ? `${val.toFixed(2)} ${sel.unit}` : `0.00 ${sel.unit}`;
      const ratio = (typeof val === "number" && Number.isFinite(val) && sel.max > sel.min) ? (val - sel.min) / (sel.max - sel.min) : 0;
      valEl.style.color = interp(sel.stops, ratio);
    }

    const gradEl = document.getElementById("ew-bc-grad");
    if (gradEl && sel.grad) gradEl.style.background = sel.grad;

    const ticksBox = document.getElementById("ew-bc-ticks");
    const spans = ticksBox ? ticksBox.querySelectorAll("span") : null;
    if (spans && spans.length >= 5) {
      const arr = [0, 0.25, 0.5, 0.75, 1].map((k, idx) => {
        const t = fmtT(sel.min + (sel.max - sel.min) * k);
        return (idx === 0 || idx === 4) ? `${t} ${sel.unit}` : t;
      });
      for (let i = 0; i < 5; i++) spans[i].textContent = arr[i];
    }
  }

  document.addEventListener("click", function (ev) {
    const sel = pickRow(ev.target);
    if (!sel) return;
    updateOnce(sel, null);

    const metaTxt = (document.getElementById("ew-bc-meta")?.textContent) || "41.0082°N, 28.9784°E";
    const m = metaTxt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    const lat = m ? parseFloat(m[1]) : 41.0082;
    const lon = m ? parseFloat(m[2]) : 28.9784;

    fetch(`https://api.open-meteo.com/v1/ecmwf?latitude=${lat}&longitude=${lon}&hourly=${sel.param}&timezone=auto&forecast_days=2`)
      .then(r => r.ok ? r.json() : null)
      .then(d => {
        const arr = d?.hourly?.[sel.param];
        const times = d?.hourly?.time || [];
        if (!Array.isArray(arr) || !arr.length) return;
        const pfx = new Date().toISOString().slice(0, 13);
        let idx = times.findIndex(t => typeof t === "string" && t.startsWith(pfx));
        if (idx < 0) idx = 0;
        const v = Number(arr[idx]);
        if (Number.isFinite(v)) updateOnce(sel, v);
      })
      .catch(() => {});
  }, true);
})();
</script>
<!-- EW_FREEZE_FREE_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", script_code + "\n</body>", 1)
else:
    html = html + "\n" + script_code

p.write_text(html, encoding="utf-8")
print("Applied EW_FREEZE_FREE_SYNC successfully.")
