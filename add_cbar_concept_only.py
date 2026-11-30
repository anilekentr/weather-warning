from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

for s_tag, e_tag in [
    ("<!-- EW_BEAD6E6_SAFE_SYNC_START -->", "<!-- EW_BEAD6E6_SAFE_SYNC_END -->"),
    ("<!-- EW_CBAR_CONCEPT_ONLY_START -->", "<!-- EW_CBAR_CONCEPT_ONLY_END -->"),
]:
    while s_tag in html and e_tag in html:
        a = html.index(s_tag)
        b = html.index(e_tag) + len(e_tag)
        html = html[:a] + html[b:]

cbar_only = """<!-- EW_CBAR_CONCEPT_ONLY_START -->
<script>
(function () {
  if (window.__ewCbarConceptOnly) return;
  window.__ewCbarConceptOnly = true;

  var RANGES = [
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", defUnit: "cm", min: 0, max: 25 },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", defUnit: "m", min: 0, max: 2 },
    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", defUnit: "mm", min: 0, max: 25 },
    { re: /sa[ğg]anak|showers/i, param: "showers", defUnit: "mm", min: 0, max: 25 },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", defUnit: "mm", min: 0, max: 30 },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", defUnit: "mm", min: 0, max: 10 },
    { re: /180\\s*m.*r[üu]zgar/i, param: "wind_speed_180m", defUnit: "km/s", min: 0, max: 100 },
    { re: /120\\s*m.*r[üu]zgar/i, param: "wind_speed_120m", defUnit: "km/s", min: 0, max: 100 },
    { re: /80\\s*m.*r[üu]zgar/i,  param: "wind_speed_80m",  defUnit: "km/s", min: 0, max: 100 },
    { re: /hamle|gust/i,           param: "wind_gusts_10m",  defUnit: "km/s", min: 0, max: 120 },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", defUnit: "°", min: 0, max: 360 },
    { re: /r[üu]zgar|wind/i,       param: "wind_speed_10m",  defUnit: "km/s", min: 0, max: 80 },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", defUnit: "hPa", min: 980, max: 1040 },
    { re: /nem|humidity/i,       param: "relative_humidity_2m", defUnit: "%", min: 0, max: 100 },
    { re: /bulut|cloud/i,         param: "cloud_cover",     defUnit: "%", min: 0, max: 100 },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", defUnit: "W/m²", min: 0, max: 1000 },
    { re: /toprak|soil/i,         param: "soil_temperature_0_to_7cm", defUnit: "°C", min: -5, max: 40 },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, param: "temperature_2m", defUnit: "°C", min: -10, max: 40 }
  ];

  var current = null;

  function pickVariable(target) {
    var panel = document.getElementById("ew-ecmwf-panel");
    if (!panel || !target || !panel.contains(target)) return null;
    var node = target;
    for (var i = 0; i < 5 && node && node !== panel; i++) {
      var uEl = node.querySelector && node.querySelector(".ew-ep-unit");
      if (uEl) {
        var unit = (uEl.textContent || "").trim();
        var leaves = node.querySelectorAll("*");
        var name = "";
        for (var j = 0; j < leaves.length; j++) {
          var el = leaves[j];
          if (el !== uEl && !uEl.contains(el) && el.children.length === 0) {
            var t = (el.textContent || "").replace(/\\s+/g, " ").trim();
            if (t) { name = t; break; }
          }
        }
        if (name) {
          for (var k = 0; k < RANGES.length; k++) {
            if (RANGES[k].re.test(name)) {
              return {
                name: name,
                unit: unit || RANGES[k].defUnit,
                param: RANGES[k].param,
                min: RANGES[k].min,
                max: RANGES[k].max
              };
            }
          }
        }
      }
      node = node.parentElement;
    }
    return null;
  }

  function fmtTick(n) {
    return Number(n).toFixed(1).replace(/\\.0$/, "");
  }

  function paintCbarConcept(item, val) {
    if (!item) return;
    var varEl = document.getElementById("ew-bc-var");
    if (varEl) varEl.textContent = item.name + " · Birim: " + item.unit;

    var valEl = document.getElementById("ew-bc-val");
    if (valEl && typeof val === "number" && isFinite(val)) {
      valEl.textContent = val.toFixed(2) + " " + item.unit;
    }

    var ticksBox = document.getElementById("ew-bc-ticks");
    var spans = ticksBox ? ticksBox.querySelectorAll("span") : null;
    if (spans && spans.length >= 5) {
      var qs = [0, 0.25, 0.5, 0.75, 1];
      for (var i = 0; i < 5; i++) {
        var t = fmtTick(item.min + (item.max - item.min) * qs[i]);
        spans[i].textContent = (i === 0 || i === 4) ? (t + " " + item.unit) : t;
      }
    }
  }

  document.addEventListener("click", function (ev) {
    var item = pickVariable(ev.target);
    if (!item) return;
    current = item;
    paintCbarConcept(item, null);

    var metaTxt = (document.getElementById("ew-bc-meta")?.textContent) || "41.0082°N, 28.9784°E";
    var m = metaTxt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    var lat = m ? parseFloat(m[1]) : 41.0082;
    var lon = m ? parseFloat(m[2]) : 28.9784;

    fetch("https://api.open-meteo.com/v1/ecmwf?latitude=" + lat + "&longitude=" + lon + "&hourly=" + item.param + "&timezone=auto&forecast_days=2")
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!current || current.param !== item.param) return;
        var arr = d && d.hourly && d.hourly[item.param];
        var times = (d && d.hourly && d.hourly.time) || [];
        if (!Array.isArray(arr) || !arr.length) return;
        var pfx = new Date().toISOString().slice(0, 13);
        var idx = times.findIndex(function (t) { return typeof t === "string" && t.indexOf(pfx) === 0; });
        if (idx < 0) idx = 0;
        var v = Number(arr[idx]);
        if (isFinite(v)) paintCbarConcept(item, v);
      })
      .catch(function () {});
  }, true);
})();
</script>
<!-- EW_CBAR_CONCEPT_ONLY_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", cbar_only + "\n</body>", 1)
else:
    html = html + "\n" + cbar_only

p.write_text(html, encoding="utf-8")
print("Added CBAR concept onto 682db51 cleanly.")
