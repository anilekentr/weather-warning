from pathlib import Path

p = Path("index.html")
html = p.read_text(encoding="utf-8", errors="replace")

start_m = "<!-- EW_CBAR_LIGHT_SYNC_START -->"
end_m = "<!-- EW_CBAR_LIGHT_SYNC_END -->"
while start_m in html and end_m in html:
    a = html.index(start_m)
    b = html.index(end_m) + len(end_m)
    html = html[:a] + html[b:]

script = """<!-- EW_CBAR_LIGHT_SYNC_START -->
<script>
(function () {
  if (window.__ewCbarLightSync) return;
  window.__ewCbarLightSync = true;

  var PARAMS = [
    { re: /kar ya[ğg][ıi][şs][ıi]|\\bsf\\b|snowfall/i, param: "snowfall", unit: "cm" },
    { re: /kar derinli[ğg]i|\\bsd\\b|snow_depth/i, param: "snow_depth", unit: "m" },
    { re: /ya[ğg]mur miktar[ıi]|\\brain\\b/i, param: "rain", unit: "mm" },
    { re: /sa[ğg]anak|showers/i, param: "showers", unit: "mm" },
    { re: /toplam ya[ğg][ıi][şs]|ya[ğg][ıi][şs]|\\btp\\b|precipitation/i, param: "precipitation", unit: "mm" },
    { re: /buharla[şs]ma|terleme|et0/i, param: "et0_fao_evapotranspiration", unit: "mm" },
    { re: /180\\s*m.*r[üu]zgar/i, param: "wind_speed_180m", unit: "km/s" },
    { re: /120\\s*m.*r[üu]zgar/i, param: "wind_speed_120m", unit: "km/s" },
    { re: /80\\s*m.*r[üu]zgar/i,  param: "wind_speed_80m",  unit: "km/s" },
    { re: /hamle|gust/i,           param: "wind_gusts_10m",  unit: "km/s" },
    { re: /r[üu]zgar.*y[öo]n|direction/i, param: "wind_direction_10m", unit: "°" },
    { re: /r[üu]zgar|wind/i,       param: "wind_speed_10m",  unit: "km/s" },
    { re: /bas[ıi]n[çc]|pressure|hpa/i, param: "surface_pressure", unit: "hPa" },
    { re: /nem|humidity/i,       param: "relative_humidity_2m", unit: "%" },
    { re: /bulut|cloud/i,         param: "cloud_cover",     unit: "%" },
    { re: /radyasyon|radiation|solar/i, param: "shortwave_radiation", unit: "W/m²" },
    { re: /toprak|soil/i,         param: "soil_temperature_0_to_7cm", unit: "°C" },
    { re: /s[ıi]cakl[ıi]k|hissedilen|[çc]iy noktas[ıi]|temperature/i, param: "temperature_2m", unit: "°C" }
  ];

  var lastPicked = null;

  function readRow(target) {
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
          for (var k = 0; k < PARAMS.length; k++) {
            if (PARAMS[k].re.test(name)) {
              return { name: name, unit: unit || PARAMS[k].unit, param: PARAMS[k].param };
            }
          }
        }
      }
      node = node.parentElement;
    }
    return null;
  }

  function setCbarText(item, val) {
    var varEl = document.getElementById("ew-bc-var");
    if (varEl) varEl.textContent = item.name + " · Birim: " + item.unit;

    var valEl = document.getElementById("ew-bc-val");
    if (valEl && typeof val === "number" && isFinite(val)) {
      valEl.textContent = val.toFixed(2) + " " + item.unit;
    }
  }

  function getCoords() {
    var txt = (document.getElementById("ew-bc-meta")?.textContent) || document.body.innerText || "";
    var m = txt.match(/(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[NSns]\\s*,\\s*(-?\\d+(?:\\.\\d+)?)\\s*°\\s*[EWew]/);
    return {
      lat: m ? parseFloat(m[1]) : 41.0082,
      lon: m ? parseFloat(m[2]) : 28.9784
    };
  }

  document.addEventListener("click", function (ev) {
    var item = readRow(ev.target);
    if (!item) return;
    lastPicked = item;
    setCbarText(item, null);

    var c = getCoords();
    var url = "https://api.open-meteo.com/v1/ecmwf?latitude=" + c.lat + "&longitude=" + c.lon + "&hourly=" + item.param + "&timezone=auto&forecast_days=2";
    fetch(url)
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) {
        if (!lastPicked || lastPicked.param !== item.param) return;
        var arr = d && d.hourly && d.hourly[item.param];
        var times = (d && d.hourly && d.hourly.time) || [];
        if (!Array.isArray(arr) || !arr.length) return;
        var pfx = new Date().toISOString().slice(0, 13);
        var idx = times.findIndex(function (t) { return typeof t === "string" && t.indexOf(pfx) === 0; });
        if (idx < 0) idx = 0;
        var v = Number(arr[idx]);
        if (isFinite(v)) setCbarText(item, v);
      })
      .catch(function () {});
  }, true);
})();
</script>
<!-- EW_CBAR_LIGHT_SYNC_END -->
"""

if "</body>" in html:
    html = html.replace("</body>", script + "\n</body>", 1)
else:
    html = html + "\n" + script

p.write_text(html, encoding="utf-8")
print("Patched CBAR light sync.")
