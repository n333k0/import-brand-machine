/* INU by ikon · web animada · shared motion (GSAP). Every block runs only if its section is on the page.
   ?at=.selector&dy=px jumps to a section without the preloader (for checks). */
(function () {
  'use strict';
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var Q = new URLSearchParams(location.search), AT = Q.get('at');
  gsap.registerPlugin(ScrollTrigger);
  var $ = function (s) { return document.querySelector(s); }, $$ = function (s) { return gsap.utils.toArray(s); };
  // split lines into characters (keeps <i> wrappers as words)
  $$('.split .ln').forEach(function (ln) {
    var t = ln.textContent; ln.textContent = '';
    t.split(' ').forEach(function (word, wi, arr) {
      var w = document.createElement('span'); w.style.display = 'inline-block'; w.style.whiteSpace = 'nowrap';
      for (var i = 0; i < word.length; i++) { var s = document.createElement('span'); s.className = 'ch'; s.textContent = word[i]; w.appendChild(s); }
      ln.appendChild(w); if (wi < arr.length - 1) ln.appendChild(document.createTextNode(' '));
    });
  });
  // preloader → hero
  var heroIn = gsap.timeline({ paused: true });
  if ($('.hero .wall')) heroIn.fromTo('.hero .wall', { clipPath: 'inset(30% 36% 30% 36% round 24px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', duration: 1.1, ease: 'power3.inOut' });
  heroIn.from('.hero .split .ch', { yPercent: 110, duration: .8, ease: 'power4.out', stagger: .03 }, $('.hero .wall') ? '-=.55' : 0)
        .from('.hero .foot, .hero .panel p, .hero .panel .btn', { y: 16, opacity: 0, duration: .3, ease: 'power2.out', stagger: .06 }, '-=.3');
  var pre = $('.pre');
  if (reduce || AT) { if (pre) pre.remove(); heroIn.progress(1); }
  else if (pre) {
    var cnt = { v: 0 };
    gsap.timeline()
      .to('.pre .g', { x: function (i) { return [90, 20, -20, -90][i]; }, duration: .9, ease: 'power2.inOut', stagger: .05 })
      .to(cnt, { v: 100, duration: 1.1, ease: 'power1.inOut', onUpdate: function () { $('.pre .cnt').textContent = Math.round(cnt.v) + '%'; } }, 0)
      .to('.pre .g', { x: 0, duration: .5, ease: 'power3.in' })
      .to('.pre', { yPercent: -100, duration: .6, ease: 'power3.inOut', onStart: function () { heroIn.play(); } })
      .set('.pre', { display: 'none' });
  } else heroIn.play();
  if (AT) window.addEventListener('load', function () { var e = $(AT); if (e) window.scrollTo(0, e.getBoundingClientRect().top + scrollY + (+Q.get('dy') || 0)); ScrollTrigger.refresh(); });

  // colour bands: tap or click opens one (hover does it on desktop)
  $$('.bands > div').forEach(function (d) { d.addEventListener('click', function () { var on = d.classList.contains('on'); $$('.bands > div').forEach(function (x) { x.classList.remove('on'); }); if (!on) d.classList.add('on'); }); });
  // clip sequence in a hero: cross-fade to the next clip every few seconds
  (function () {
    var seq = $$('.hero .seq'); if (seq.length < 2 || reduce) return;
    var i = 0;
    setInterval(function () {
      var n = (i + 1) % seq.length;
      if (seq[n].readyState < 2) { seq[n].preload = 'auto'; seq[n].load(); return; }  // not ready yet: keep the current clip, try again next time
      seq[n].currentTime = 0; seq[n].play().catch(function () {});
      seq[n].classList.add('on'); seq[i].classList.remove('on');
      var old = seq[i]; setTimeout(function () { old.pause(); }, 800); i = n;
    }, 4200);
  })();

  // v5 photo slider: photo, title, line and button change together every few seconds; the bars can be tapped
  (function () {
    var ps = $$('.hero.pslider .ps'), bs = $$('.hero.pslider .pbars button'); if (ps.length < 2) return;
    var i = 0, t;
    function go(n) {
      ps[i].classList.remove('on'); bs[i].classList.remove('on'); i = n; ps[i].classList.add('on'); ps[i].parentNode.style.setProperty('--pfg', getComputedStyle(ps[i]).getPropertyValue('--fg'));
      void bs[i].offsetWidth; bs[i].classList.add('on');
      clearTimeout(t); if (!reduce) t = setTimeout(function () { go((i + 1) % ps.length); }, 5200);
    }
    ps[0].parentNode.style.setProperty('--pfg', getComputedStyle(ps[0]).getPropertyValue('--fg'));
    bs.forEach(function (b, k) { b.addEventListener('click', function () { go(k); }); });
    if (!reduce) t = setTimeout(function () { go(1); }, 5200);
  })();

  // announcement bar gone: the menu moves up to its normal place
  (function () {
    var ann = $('.ann'); if (!ann) return;
    var on = function () { document.body.classList.toggle('past', scrollY > ann.offsetHeight + 4); };
    on(); addEventListener('scroll', on, { passive: true });
  })();

  // slider hero
  var slides = $$('.hero.slider .slide');
  if (slides.length) {
    var dots = $$('.hero.slider .dots b'), cur = 0, busy = false, timer;
    var play = function (i) { var v = slides[i].querySelector('video'); if (v) v.play().catch(function () {}); };
    var bars = function () {
      clearTimeout(timer); dots.forEach(function (d, i) { gsap.killTweensOf(d); gsap.set(d, { scaleX: i < cur ? 1 : 0 }); });
  if (reduce) return;
      gsap.to(dots[cur], { scaleX: 1, duration: 4.5, ease: 'none' });
      timer = setTimeout(function () { go((cur + 1) % slides.length); }, 4500);
    };
    var go = function (n, x, y) {
      if (busy || n === cur) return; busy = true;
      var a = slides[cur], b = slides[n]; x = x == null ? 50 : x; y = y == null ? 50 : y;
      gsap.set(b, { zIndex: 2 }); gsap.set(a, { zIndex: 1 }); b.classList.add('on'); play(n);
      gsap.fromTo(b, { clipPath: 'circle(0% at ' + x + '% ' + y + '%)' }, { clipPath: 'circle(150% at ' + x + '% ' + y + '%)', duration: reduce ? 0 : .9, ease: 'power3.inOut',
        onComplete: function () { a.classList.remove('on'); gsap.set(a, { clipPath: 'circle(0% at 50% 50%)' }); busy = false; } });
      gsap.from(b.querySelectorAll('.ln'), { yPercent: 40, opacity: 0, duration: .5, ease: 'power3.out', stagger: .08, delay: .35 });
      cur = n; bars();
    };
    $('.hero.slider').addEventListener('click', function (e) {
      if (e.target.closest('a')) return;
      var r = this.getBoundingClientRect(); go((cur + 1) % slides.length, (e.clientX - r.left) / r.width * 100, (e.clientY - r.top) / r.height * 100);
    });
    play(0); bars();
  }
  if (reduce) return;

  // manifesto: words light up
  $$('.mani p').forEach(function (p) {
    var html = p.textContent.trim().split(/\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    p.innerHTML = html;
    gsap.to(p.querySelectorAll('.w'), { opacity: 1, stagger: .1, ease: 'none', scrollTrigger: { trigger: p, start: 'top 78%', end: 'bottom 45%', scrub: .4 } });
  });
  // big clip: the frame opens from a rounded window while you arrive
  $$('.bigv .frame').forEach(function (f) {
    gsap.fromTo(f, { clipPath: 'inset(12% 26% 0% 26% round 28px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'none', scrollTrigger: { trigger: f, start: 'top 90%', end: 'top 20%', scrub: .5 } });
  });
  $$('.bigv h2 .ch, .cols h2 .ch, .end h2 .ch, .steps h2 .ch').forEach(function () {});
  ['.bigv', '.cols', '.end', '.steps'].forEach(function (sel) {
    $$(sel).forEach(function (sec) {
      var ch = sec.querySelectorAll('h2 .ch'); if (!ch.length) return;
      gsap.from(ch, { yPercent: 110, stagger: .025, duration: .7, ease: 'power4.out', scrollTrigger: { trigger: sec, start: 'top 62%' } });
    });
  });
  // gallery: native sideways scroll + drag with the mouse (photos only)
  $$('.gal .track').forEach(function (tr) {
    var down = false, x0 = 0, s0 = 0;
    tr.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; x0 = e.clientX; s0 = tr.scrollLeft; tr.classList.add('drag'); tr.setPointerCapture(e.pointerId); });
    tr.addEventListener('pointermove', function (e) { if (down) tr.scrollLeft = s0 - (e.clientX - x0); });
    ['pointerup', 'pointercancel'].forEach(function (ev) { tr.addEventListener(ev, function () { down = false; tr.classList.remove('drag'); }); });
    gsap.from(tr.children, { x: 80, opacity: 0, stagger: .05, duration: .6, ease: 'power3.out', scrollTrigger: { trigger: tr, start: 'top 82%' } });
  });
  // shop grid
  $$('.shop .grid').forEach(function (g) { gsap.from(g.children, { y: 40, opacity: 0, stagger: .05, duration: .5, ease: 'power3.out', scrollTrigger: { trigger: g, start: 'top 85%' } }); });
  // stack
  $$('.stack .card').forEach(function (c, i, all) {
    if (i === all.length - 1) return;
    gsap.to(c, { scale: .94, ease: 'none', scrollTrigger: { trigger: all[i + 1], start: 'top bottom', end: 'top 13%', scrub: true } });
  });
  // colour bands rise one by one
  $$('.bands').forEach(function (b) { gsap.from(b.children, { scaleY: 0, stagger: .05, duration: .6, ease: 'power3.out', scrollTrigger: { trigger: b, start: 'top 80%' } }); });
  // steps
  $$('.steps .row > div').forEach(function (d, i) { gsap.from(d, { y: 40, opacity: 0, duration: .5, delay: i * .08, ease: 'power3.out', scrollTrigger: { trigger: d, start: 'top 85%' } }); });
  // stream
  $$('.stream .row').forEach(function (row) {
    row.innerHTML += row.innerHTML;
    var loop = gsap.to(row, { xPercent: -50, duration: 30, ease: 'none', repeat: -1 });
    ScrollTrigger.create({ onUpdate: function (s) { var v = Math.min(Math.abs(s.getVelocity()) / 400, 4); gsap.to(loop, { timeScale: 1 + v, duration: .2, overwrite: true }); gsap.to(loop, { timeScale: 1, duration: 1, delay: .25 }); } });
  });
  // end: the dog peeks up
  $$('.end .dog').forEach(function (d) { gsap.from(d, { yPercent: 60, duration: .8, ease: 'power3.out', scrollTrigger: { trigger: d, start: 'top 98%' } }); });
})();
