/* Sizes every video to its own aspect ratio so there is no black frame around it. */
(function () {
  function fit(v) {
    function go() {
      if (!v.videoWidth) return;
      var a = v.videoWidth / v.videoHeight;
      var frame = v.closest('.frame');
      if (frame) { frame.style.aspectRatio = a; return; }
      if (v.closest('dialog.lightbox')) return;
      v.style.aspectRatio = a;
      v.style.maxWidth = Math.floor(window.innerHeight * 0.8 * a) + 'px';
    }
    if (v.readyState >= 1) go(); else v.addEventListener('loadedmetadata', go);
  }
  document.querySelectorAll('video:not(.hero-video):not(.loopvid)').forEach(fit);
})();
