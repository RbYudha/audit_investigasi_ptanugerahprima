/* ==========================================================================
   NAVIGASI & SCALING PRESENTASI (100% OFFLINE, ZERO DEPENDENCY)
   Shortcut:
     ← / → / Space / PgUp / PgDn : Pindah slide
     Home / End                  : Slide pertama / terakhir
     O / Esc                     : Buka / tutup overview slide
     F                           : Layar penuh (fullscreen)
     Ctrl + P                    : Cetak / Export PDF
   ========================================================================== */

(function () {
  const SLIDE_W = 1280;
  const SLIDE_H = 720;

  const stage = document.getElementById('deckStage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const counterEl = document.getElementById('slideCounter');
  const progressBar = document.getElementById('progressBar');
  const overviewBtn = document.getElementById('overviewBtn');
  const overviewClose = document.getElementById('overviewClose');
  const overviewModal = document.getElementById('overviewModal');
  const overviewGrid = document.getElementById('overviewGrid');
  const fullscreenBtn = document.getElementById('fullscreenBtn');
  const printBtn = document.getElementById('printBtn');

  let current = 0;

  function fitStage() {
    if (!stage) return;
    const padX = 32;
    const padY = 64;
    const scaleX = (window.innerWidth - padX) / SLIDE_W;
    const scaleY = (window.innerHeight - padY) / SLIDE_H;
    const scale = Math.min(scaleX, scaleY, 1.35);
    stage.style.transform = `scale(${scale})`;
  }

  function buildOverview() {
    if (!overviewGrid) return;
    overviewGrid.innerHTML = '';
    slides.forEach((slide, idx) => {
      const title = slide.dataset.title || `Slide ${idx + 1}`;
      const desc = slide.dataset.desc || '';
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'ov-card' + (idx === current ? ' is-current' : '');
      btn.innerHTML = `
        <div class="ov-card__num">SLIDE ${String(idx + 1).padStart(2, '0')}</div>
        <div class="ov-card__title">${title}</div>
        <div class="ov-card__desc">${desc}</div>
      `;
      btn.addEventListener('click', () => {
        goTo(idx);
        toggleOverview(false);
      });
      overviewGrid.appendChild(btn);
    });
  }

  function updateUI() {
    slides.forEach((s, i) => {
      s.classList.toggle('is-active', i === current);
    });
    if (counterEl) {
      counterEl.textContent = `${String(current + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}`;
    }
    if (prevBtn) prevBtn.disabled = current === 0;
    if (nextBtn) nextBtn.disabled = current === slides.length - 1;
    if (progressBar) {
      const pct = slides.length > 1 ? ((current + 1) / slides.length) * 100 : 100;
      progressBar.style.width = `${pct}%`;
    }
    if (overviewGrid) {
      Array.from(overviewGrid.children).forEach((el, i) => {
        el.classList.toggle('is-current', i === current);
      });
    }
    try {
      history.replaceState(null, '', `#slide-${current + 1}`);
    } catch (_) {}
  }

  function goTo(idx) {
    if (idx < 0 || idx >= slides.length) return;
    current = idx;
    updateUI();
  }

  function next() {
    if (current < slides.length - 1) goTo(current + 1);
  }

  function prev() {
    if (current > 0) goTo(current - 1);
  }

  function toggleOverview(force) {
    if (!overviewModal) return;
    const isOpen = overviewModal.classList.contains('is-open');
    const shouldOpen = typeof force === 'boolean' ? force : !isOpen;
    overviewModal.classList.toggle('is-open', shouldOpen);
  }

  function toggleFullscreen() {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.().catch(() => {});
    } else {
      document.exitFullscreen?.().catch(() => {});
    }
  }

  function initFromHash() {
    const m = window.location.hash.match(/^#slide-(\d+)$/);
    if (m) {
      const n = parseInt(m[1], 10) - 1;
      if (n >= 0 && n < slides.length) current = n;
    }
  }

  prevBtn?.addEventListener('click', prev);
  nextBtn?.addEventListener('click', next);
  overviewBtn?.addEventListener('click', () => toggleOverview());
  overviewClose?.addEventListener('click', () => toggleOverview(false));
  fullscreenBtn?.addEventListener('click', toggleFullscreen);
  printBtn?.addEventListener('click', () => window.print());

  document.addEventListener('keydown', (e) => {
    const isOverview = overviewModal?.classList.contains('is-open');
    if (e.key === 'Escape') {
      if (isOverview) toggleOverview(false);
      return;
    }
    if (e.key === 'o' || e.key === 'O') {
      toggleOverview();
      return;
    }
    if (isOverview) return;

    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault();
      next();
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      prev();
    } else if (e.key === 'Home') {
      e.preventDefault();
      goTo(0);
    } else if (e.key === 'End') {
      e.preventDefault();
      goTo(slides.length - 1);
    } else if (e.key === 'f' || e.key === 'F') {
      toggleFullscreen();
    }
  });

  window.addEventListener('resize', fitStage);
  window.addEventListener('beforeprint', () => {
    if (stage) stage.style.transform = 'none';
  });
  window.addEventListener('afterprint', fitStage);

  initFromHash();
  buildOverview();
  updateUI();
  fitStage();
})();
