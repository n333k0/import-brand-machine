/* scrolling strips (announcement bar, tickers, word stream): repeat the text until it always covers the screen,
   so no empty space shows on wide screens or before the fonts load; the speed stays the same */
(function () {
  var tracks = [].slice.call(document.querySelectorAll('.ann > div, .band > div, .stream .row, .mq > div'));
  if (!tracks.length) return;
  tracks.forEach(function (el) {
    el.dataset.src = el.innerHTML;
    el.dataset.dur = parseFloat(getComputedStyle(el).animationDuration) || 0;
  });
  function fill() {
    tracks.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect().width || innerWidth;
      el.innerHTML = el.dataset.src;
      var unit = el.scrollWidth || el.getBoundingClientRect().width;
      if (!unit) return;
      var n = Math.max(1, Math.ceil((2 * box + 40) / unit));
      if (n > 1) el.innerHTML = new Array(n + 1).join(el.dataset.src);
      if (+el.dataset.dur) el.style.animationDuration = (el.dataset.dur * n) + 's';
    });
  }
  fill();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fill);
  addEventListener('load', fill);
  var t; addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fill, 200); });
})();
