<!doctype html>
<html lang="kk" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* the client's fonts (see ../fonts). KZKlementina-KZ = KZKlementina with a clearer ү:
         assets/fonts/make-klementina-kz.py */
      @font-face { font-family: "KZ Klementina"; src: url("assets/fonts/KZKlementina-KZ.otf") format("opentype"); }
      @font-face { font-family: "Gotham"; font-style: italic; font-weight: 500;
                   src: url("assets/fonts/Gotham-MediumItalic.ttf") format("truetype"); }
      :root {
        --brand: #3c4d7d;
        --brand-deep: #23305a;
        --ink: #ffffff;
        --font: "Gotham", sans-serif;
        --heavy: "Montserrat", sans-serif;
        --script: "KZ Klementina", cursive;
        --script-ink: #2a4a9e;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { width: 100%; height: 100%; position: relative; font-family: var(--font); overflow: hidden; }

      #frame { position: absolute; inset: 0; transform-origin: 50% 30%; }
      #src { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }

      /* captions: one page at a time, stacked lines in the upper third */
      .page { position: absolute; left: 0; right: 0; top: 250px; z-index: 10;
              display: flex; flex-direction: column; align-items: center; }
      .ln { max-width: 860px; text-align: center; color: var(--ink); }
      .ln.small { text-align: left; }
      .ln .w { display: inline-block; }
      .small { font-weight: 500; font-style: italic; font-size: 44px; line-height: 1.22;
               text-shadow: 0 2px 6px rgba(0,0,0,0.65), 0 0 2px rgba(0,0,0,0.6); }
      .big { font-family: var(--heavy); font-weight: 900; line-height: 1.0; letter-spacing: 0.005em; margin: 4px 0;
             text-shadow: 0 6px 18px rgba(0,0,0,0.55), 0 2px 0 rgba(0,0,0,0.35); }
      .script { font-family: var(--script); font-weight: 400; font-size: 136px; line-height: 1.0;
                color: var(--script-ink);
                text-shadow: 0 0 14px #fff, 0 0 5px #fff, 0 0 2px #fff; }
      .scriptsoft { font-family: var(--script); font-weight: 400; font-size: 76px; line-height: 1.0;
                color: var(--script-ink); text-shadow: 0 0 12px #fff, 0 0 4px #fff; }
      /* hook: script pair staggered around FCC like the reference */
      .ln.script { position: relative; left: -110px; top: 34px; }
      .ln.scriptsoft { position: relative; left: 130px; top: -26px; }
      .num { font-variant-numeric: tabular-nums; }

      /* end card */
      #endcard { position: absolute; inset: 0; z-index: 20; }
      #endcard .bg { position: absolute; inset: 0; background: linear-gradient(180deg, var(--brand) 0%, var(--brand-deep) 100%); }
      #endcard .content { position: absolute; left: 0; right: 0; top: 470px; text-align: center; color: var(--ink); padding: 0 170px; }
      #endcard .brand { font-family: var(--heavy); font-weight: 900; font-size: 80px; line-height: 1.0; letter-spacing: 0.01em; }
      #endcard .sub { margin-top: 22px; font-weight: 500; font-style: italic; font-size: 30px; opacity: 0.85; letter-spacing: 0.04em; }
      #endcard .cta {
        display: inline-flex; align-items: center; gap: 22px; margin-top: 90px;
        background: #128c4a; color: #fff; padding: 26px 40px; border-radius: 999px;
        font-family: var(--heavy); font-weight: 900; font-size: 40px; box-shadow: 0 18px 40px rgba(0,0,0,0.35);
      }
      #endcard .cta svg { width: 54px; height: 54px; }
      #endcard .ctanote { margin-top: 34px; font-weight: 500; font-style: italic; font-size: 36px; }
      #endcard .meta { margin-top: 70px; font-weight: 500; font-style: italic; font-size: 30px; line-height: 1.5; opacity: 0.9; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
      <div id="frame">
        <video id="src" class="clip" src="assets/source.mp4" data-start="0" data-duration="__VIDEO_LEN__"
               data-has-audio="true" data-track-index="0" playsinline></video>
      </div>

<!--CAPTIONS-->

      <div id="endcard" class="clip" data-start="__END_START__" data-duration="__END_DUR__" data-track-index="8">
        <div class="bg"></div>
        <div class="content">
          <div class="brand">FIRST<br />CONCRETE<br />COMPANY</div>
          <div class="sub">ЖАБЫН ПЛИТАЛАРЫ<br />ЗАУЫТТАН ТІКЕЛЕЙ</div>
          <div class="cta">
            <svg viewBox="0 0 64 64" fill="none" stroke="#fff" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
              <path d="M32 6C17.6 6 6 17.2 6 31c0 5 1.5 9.6 4.1 13.5L7 58l14-3.6C24.4 56.4 28.1 57 32 57c14.4 0 26-11.2 26-26S46.4 6 32 6z"/>
              <path d="M23 22c1 6 6 13 13 16l4-4 6 3c-1 5-5 6-8 5-9-3-15-10-17-18 0-3 2-6 5-7l3 6-3 3"/>
            </svg>
            <span>WhatsApp-қа жазыңыз</span>
          </div>
          <div class="ctanote">Бағасын біліңіз — делдалсыз!</div>
          <div class="meta">Шымкент, Жұлдыз<br />индустриялық аймағы, 165/3<br />@first_concrete_company</div>
        </div>
      </div>
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      const tl = gsap.timeline({ paused: true });

      // slow push on the presenter, reset on the first b-roll cut
      tl.fromTo("#frame", { scale: 1.0 }, { scale: 1.07, duration: 6.3, ease: "none" }, 0);
      tl.set("#frame", { scale: 1.0 }, 6.3);

      // captions: every word appears when it is spoken
      //CAPTIONS_JS

      // end card
      const E = __END_START__;
      tl.fromTo("#endcard .bg", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, E);
      tl.fromTo("#endcard .brand", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, E + 0.2);
      tl.fromTo("#endcard .sub", { opacity: 0 }, { opacity: 0.85, duration: 0.4 }, E + 0.45);
      tl.fromTo("#endcard .cta", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, E + 0.65);
      tl.fromTo("#endcard .ctanote", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35 }, E + 0.95);
      tl.fromTo("#endcard .meta", { opacity: 0 }, { opacity: 0.9, duration: 0.4 }, E + 1.15);
      tl.to("#endcard .cta", { scale: 1.06, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }, E + 1.85);

      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
