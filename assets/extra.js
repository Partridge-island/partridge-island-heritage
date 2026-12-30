// Make browser/Android Back button close the photo lightbox and keep scroll position
(function () {
  var lightboxOpen = false;
  var closedByPopstate = false;

  function hookLightbox() {
    if (typeof lightbox === "undefined" || !lightbox || lightbox._piHooked) return;
    lightbox._piHooked = true;

    lightbox.on("open", function () {
      lightboxOpen = true;
      closedByPopstate = false;
      try {
        history.pushState({ piLightbox: true }, "", window.location.href);
      } catch (e) {}
    });

    lightbox.on("close", function () {
      var wasOpen = lightboxOpen;
      lightboxOpen = false;
      if (wasOpen && !closedByPopstate && history.state && history.state.piLightbox) {
        try {
          history.back();
        } catch (e) {}
      }
      closedByPopstate = false;
    });

    window.addEventListener("popstate", function () {
      if (lightboxOpen) {
        closedByPopstate = true;
        lightbox.close();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    hookLightbox();
    setTimeout(hookLightbox, 300);
    setTimeout(hookLightbox, 1000);
  });
})();
