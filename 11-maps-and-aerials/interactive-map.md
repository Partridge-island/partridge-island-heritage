# Interactive Heritage Map

Tap any marker or outline on the map to see its name, theme, dates, location confidence, notes and sources. Use the filter buttons to show or hide themes, or [download the raw GeoJSON](partridge-island-heritage-map.geojson).

<div class="map-filters" id="pi-map-filters"></div>
<div id="pi-map" aria-label="Interactive heritage map of Partridge Island"></div>
<p id="pi-map-status" style="font-size:0.82rem;opacity:0.8;margin-top:0.5rem;">Loading heritage map features...</p>

<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin=""></script>
<script>
(function () {
  function initMap() {
    var el = document.getElementById("pi-map");
    if (!el || typeof L === "undefined") return;

    var map = L.map("pi-map", {
      center: [45.2388, -66.0538],
      zoom: 16,
      maxZoom: 19
    });

    var osm = L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
      attribution: "&copy; OpenStreetMap contributors"
    });

    var sat = L.tileLayer("https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}", {
      maxZoom: 19,
      attribution: "Tiles &copy; Esri"
    });

    osm.addTo(map);
    L.control.layers({ "Street Map": osm, "Satellite": sat }, null, { position: "topright" }).addTo(map);

    function esc(s) {
      return String(s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    }

    function popupHtml(p) {
      var parts = ["<strong>" + esc(p.title || p.name || "Feature") + "</strong>"];
      if (p.theme) parts.push("<br><em>" + esc(p.theme) + "</em>");
      if (p.dates) parts.push("<br><b>Dates:</b> " + esc(p.dates));
      if (p.location) parts.push("<br><b>Location:</b> " + esc(p.location));
      if (p.notes) parts.push("<br><b>Notes:</b> " + esc(p.notes));
      if (p.sources) parts.push("<br><span style='font-size:0.8em;opacity:0.85'><b>Sources:</b> " + esc(p.sources) + "</span>");
      return parts.join("");
    }

    fetch("../partridge-island-heritage-map.geojson")
      .then(function (r) { return r.json(); })
      .then(function (data) {
        var allFeatures = data.features || [];
        var themes = [];
        allFeatures.forEach(function (f) {
          var th = (f.properties && f.properties.theme) || "Other";
          if (themes.indexOf(th) === -1) themes.push(th);
        });
        themes.sort();

        var activeTheme = "ALL";
        var layerGroup = L.featureGroup().addTo(map);

        function render() {
          layerGroup.clearLayers();
          var filtered = activeTheme === "ALL"
            ? allFeatures
            : allFeatures.filter(function (f) { return ((f.properties && f.properties.theme) || "Other") === activeTheme; });

          var geoLayer = L.geoJSON(filtered, {
            pointToLayer: function (feature, latlng) {
              var color = (feature.properties && feature.properties["marker-color"]) || "#2c7a7b";
              return L.circleMarker(latlng, {
                radius: 7,
                fillColor: color,
                color: "#ffffff",
                weight: 1.5,
                opacity: 1,
                fillOpacity: 0.9
              });
            },
            style: function (feature) {
              var p = feature.properties || {};
              return {
                color: p.stroke || p["marker-color"] || "#2c7a7b",
                weight: p["stroke-width"] || 2,
                fillColor: p.fill || p["marker-color"] || "#2c7a7b",
                fillOpacity: p["fill-opacity"] != null ? p["fill-opacity"] : 0.2
              };
            },
            onEachFeature: function (feature, layer) {
              if (feature.properties) {
                layer.bindPopup(popupHtml(feature.properties), { maxWidth: 290 });
              }
            }
          });

          geoLayer.addTo(layerGroup);
          var st = document.getElementById("pi-map-status");
          if (st) st.textContent = "Showing " + filtered.length + " of " + allFeatures.length + " mapped features.";
        }

        var filtersEl = document.getElementById("pi-map-filters");
        if (filtersEl) {
          var btnList = ["ALL"].concat(themes);
          btnList.forEach(function (th) {
            var btn = document.createElement("button");
            btn.type = "button";
            btn.className = "map-filter-btn" + (th === "ALL" ? " active" : "");
            btn.textContent = th === "ALL" ? "All (" + allFeatures.length + ")" : th;
            btn.addEventListener("click", function () {
              activeTheme = th;
              filtersEl.querySelectorAll(".map-filter-btn").forEach(function (b) { b.classList.remove("active"); });
              btn.classList.add("active");
              render();
            });
            filtersEl.appendChild(btn);
          });
        }

        render();
        if (layerGroup.getLayers().length > 0) {
          try { map.fitBounds(layerGroup.getBounds().pad(0.08)); } catch (e) {}
        }
      })
      .catch(function (err) {
        var st = document.getElementById("pi-map-status");
        if (st) st.textContent = "Could not load map data: " + err;
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initMap);
  } else {
    initMap();
  }
})();
</script>
