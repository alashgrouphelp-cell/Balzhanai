<!doctype html>
<html lang="kk" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {
        --brand: #3c4d7d;
        --brand-deep: #23305a;
        --accent: #ffd23f;
        --ink: #ffffff;
        --font: "Montserrat", sans-serif;
      }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
      #root { width: 100%; height: 100%; position: relative; font-family: var(--font); overflow: hidden; }

      #frame { position: absolute; inset: 0; transform-origin: 50% 30%; }
      #src { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }

      /* top brand tag */
      #tag { position: absolute; left: 0; right: 0; top: 300px; text-align: center; z-index: 6; }
      #tag .pill {
        display: inline-flex; align-items: center; gap: 16px;
        background: var(--brand); color: var(--ink);
        padding: 18px 34px; border-radius: 999px;
        font-weight: 800; font-size: 30px; letter-spacing: 0.05em;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
      }
      #tag .dot { width: 14px; height: 14px; border-radius: 50%; background: var(--accent); }
      #tag .city { font-weight: 600; opacity: 0.85; letter-spacing: 0.04em; }

      /* captions */
      .cap { position: absolute; left: 0; right: 0; top: 1030px; height: 220px; z-index: 10;
             display: flex; align-items: flex-end; justify-content: center; }
      .cap-in {
        width: 740px; text-align: center; line-height: 1.08;
        font-weight: 900; font-size: 68px; color: var(--ink);
        letter-spacing: -0.01em;
        text-shadow: 0 4px 0 rgba(0,0,0,0.55), 0 0 18px rgba(0,0,0,0.55), 0 0 3px #000;
        -webkit-text-stroke: 2px rgba(0,0,0,0.6);
        paint-order: stroke fill;
      }
      .cap-in .k { color: var(--accent); }

      /* size card */
      #sizecard { position: absolute; left: 0; right: 0; top: 470px; z-index: 7; text-align: center; }
      #sizecard .panel {
        display: inline-block; width: 800px; padding: 40px 30px 46px;
        background: rgba(35, 48, 90, 0.92); border-radius: 36px;
        border: 3px solid rgba(255,255,255,0.18);
        box-shadow: 0 24px 60px rgba(0,0,0,0.45);
        color: var(--ink);
      }
      #sizecard .label { font-weight: 700; font-size: 32px; letter-spacing: 0.05em; opacity: 0.85; }
      #sizecard .big { font-weight: 900; font-size: 150px; line-height: 1.05; letter-spacing: -0.03em; margin-top: 8px; }
      #sizecard .big .u { font-size: 80px; color: var(--accent); }
      #sizecard .gost {
        display: inline-block; margin-top: 18px; padding: 12px 30px; border-radius: 16px;
        background: var(--accent); color: var(--brand-deep); font-weight: 900; font-size: 44px; letter-spacing: 0.08em;
      }

      /* end card */
      #endcard { position: absolute; inset: 0; z-index: 20; }
      #endcard .bg { position: absolute; inset: 0; background: linear-gradient(180deg, var(--brand) 0%, var(--brand-deep) 100%); }
      #endcard .content { position: absolute; left: 0; right: 0; top: 540px; text-align: center; color: var(--ink); padding: 0 170px; }
      #endcard .brand { font-weight: 900; font-size: 80px; line-height: 1.0; letter-spacing: 0.01em; }
      #endcard .sub { margin-top: 22px; font-weight: 600; font-size: 30px; opacity: 0.85; letter-spacing: 0.04em; }
      #endcard .cta {
        display: inline-flex; align-items: center; gap: 22px; margin-top: 90px;
        background: #128c4a; color: #fff; padding: 26px 40px; border-radius: 999px;
        font-weight: 900; font-size: 42px; box-shadow: 0 18px 40px rgba(0,0,0,0.35);
      }
      #endcard .cta svg { width: 54px; height: 54px; }
      #endcard .ctanote { margin-top: 34px; font-weight: 700; font-size: 36px; }
      #endcard .meta { margin-top: 70px; font-weight: 600; font-size: 30px; line-height: 1.5; opacity: 0.9; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="__TOTAL__" data-width="1080" data-height="1920">
      <div id="frame">
        <video id="src" class="clip" src="assets/source.mp4" data-start="0" data-duration="__VIDEO_LEN__"
               data-has-audio="true" data-track-index="0" playsinline></video>
      </div>

      <div id="tag" class="clip" data-start="0.3" data-duration="5.8" data-track-index="2">
        <div class="pill"><span class="dot"></span><span>FIRST CONCRETE COMPANY</span><span class="city">· ШЫМКЕНТ</span></div>
      </div>

      <div id="sizecard" class="clip" data-start="24.1" data-duration="4.9" data-track-index="3">
        <div class="panel">
          <div class="label">ЖАБЫН ПЛИТАЛАРЫНЫҢ ҰЗЫНДЫҒЫ</div>
          <div class="big">1,8 – 7,6<span class="u"> м</span></div>
          <div class="gost">ГОСТ</div>
        </div>
      </div>

<!--CAPTIONS-->

      <div id="endcard" class="clip" data-start="36.75" data-duration="3.85" data-track-index="8">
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

      // brand tag
      tl.fromTo("#tag .pill", { opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.3);
      tl.to("#tag .pill", { opacity: 0, y: -30, duration: 0.3, ease: "power2.in" }, 5.75);

      // size card
      tl.fromTo("#sizecard .panel", { opacity: 0, scale: 0.85, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.8)" }, 24.1);
      tl.fromTo("#sizecard .gost", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.5)" }, 25.9);
      tl.to("#sizecard .panel", { opacity: 0, scale: 0.95, duration: 0.25, ease: "power2.in" }, 28.75);

      // captions
      //CAPTIONS_JS

      // end card
      tl.fromTo("#endcard .bg", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, 36.75);
      tl.fromTo("#endcard .brand", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 36.95);
      tl.fromTo("#endcard .sub", { opacity: 0 }, { opacity: 0.85, duration: 0.4 }, 37.2);
      tl.fromTo("#endcard .cta", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 37.4);
      tl.fromTo("#endcard .ctanote", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.35 }, 37.7);
      tl.fromTo("#endcard .meta", { opacity: 0 }, { opacity: 0.9, duration: 0.4 }, 37.9);
      tl.to("#endcard .cta", { scale: 1.06, duration: 0.35, yoyo: true, repeat: 1, ease: "sine.inOut" }, 38.6);

      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
