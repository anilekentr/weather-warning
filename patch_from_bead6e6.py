from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

marker_start = "<!-- EW_BEAD6E6_SAFE_SYNC_START -->"
marker_end = "<!-- EW_BEAD6E6_SAFE_SYNC_END -->"

while marker_start in html and marker_end in html:
    a = html.index(marker_start)
    b = html.index(marker_end) + len(marker_end)
    html = html[:a] + html[b:]

safe_patch = """<!-- EW_BEAD6E6_SAFE_SYNC_START -->
<script>
(function () {
  if (window.__ewBead6e6SafeSync) return;
  window.__ewBead6e6SafeSync = true;

  var activeSpec = null;
  var lastCoordKey = "";
  var lastFetchedVal = null;

  var SPECS = [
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

  function extractFromPanelTarget(target) {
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
            if (t) {
              name = t;
              break;
            }
          }
        }
        if (name) {
          for (var k = 0; k < SPECS.length; k++) {
            if (SPECS[k].re.test(name)) {
              return {
                name: name,
                unit: unit || SPECS[k].defUnit,
                param: SPECS[k].param,
                min: SPECS[k].min,
                max: SPECS[k].max
              };
            }
          }
        }
      }
      node = node.parentElement;
    }
    return null;
  }

  function formatTick(num) {
    if (!isFinite(num)) return "0";
    return Number(num).toFixed(1).replace(/\\.0$/, "");
  }

  function applyLabelsOnly(spec, val) {
    if (!spec) return;
    var varEl = document.getElementById("ew-bc-var");
    if (varEl) {
      varEl.textContent = spec.name + " · Birim: " + spec.unit;
    }

    var valEl = document.getElementById("ew-bc-val");
    if (valEl && typeof val === "number" && isFinite(val)) {
      valEl.textContent = val.toFixed(2) + " " + spec.unit;
    }

    var ticksBox = document.getElementById("ew-bc-ticks");
    var spans = ticksBox ? ticksBox.querySelectorAll("span") : null;
    if (spans && spans.length >= 5) {
      var ratios = [0, 0.25, 0.5, 0.75, 1];
      for (var idx = 0; idx < 5; idx++) {
        var raw = spec.min + (spec.max - spec.min) * ratios[idx];
        var label = formatTick(raw);
        spans[idx].textContent = (idx === 0 || idx === 4) ? (label + " " + spec.unit) : label;
      }
    }
  }

  function readCoords() {
    var meta = document.getElementById("ew-bc-meta");
    var txt = (meta && meta.textContent) || document.body.innerText || "";
    var m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    if (m) {
      return { lat: parseFloat(m[1]), lon: parseFloat(m[2]) };
    }
    return { lat: 41.0082, lon: 28.9784 };
  }

  document.addEventListener("click", function (ev) {
    var picked = extractFromPanelTarget(ev.target);
    if (!picked) return;

    activeSpec = picked;
    lastCoordKey = "";
    lastFetchedVal = null;
    applyLabelsOnly(activeSpec, null);

    var coords = readCoords();
    var key = activeSpec.param + "|" + coords.lat.toFixed(3) + "|" + coords.lon.toFixed(3);
    if (key === lastCoordKey && typeof lastFetchedVal === "number") {
      applyLabelsOnly(activeSpec, lastFetchedVal);
      return;
    }

    var url = "https://api.open-meteo.com/v1/ecmwf?latitude=" +
      encodeURIComponent(coords.lat) +
      "&longitude=" + encodeURIComponent(coords.lon) +
      "&hourly=" + encodeURIComponent(activeSpec.param) +
      "&timezone=auto&forecast_days=2";

    fetch(url)
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (data) {
        if (!activeSpec || activeSpec.param !== picked.param) return;
        var arr = data && data.hourly && data.hourly[picked.param];
        var times = (data && data.hourly && data.hourly.time) || [];
        if (!Array.isArray(arr) || arr.length === 0) return;

        var nowPrefix = new Date().toISOString().slice(0, 13);
        var idx = -1;
        for (var i = 0; i < times.length; i++) {
          if (typeof times[i] === "string" && times[i].indexOf(nowPrefix) === 0) {
            idx = i;
            break;
          }
        }
        if (idx < 0) idx = 0;

        var num = Number(arr[idx]);
        if (isFinite(num)) {
          lastCoordKey = key;
          lastFetchedVal = num;
          applyLabelsOnly(activeSpec, num);
        }
      })
      .catch(function () {});
  }, true);
})();
</script>
<!-- EW_BEAD6E6_SAFE_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", safe_patch + "\n</body>", 1)
else:
    html = html + "\n" + safe_patch

p.write_text(html, encoding="utf-8")
print("Patched safely onto bead6e6 base.")
