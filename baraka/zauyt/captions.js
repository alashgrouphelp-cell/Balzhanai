// Captions for the BARAKA zauyt video, rebuilt at 1080x1920.
// Timings are frame numbers (30 fps) taken from the captioned reference edit (v2),
// then mapped onto the HQ original (new 2014 voiceover) with shift().
const FPS = 30;
const SZ = { n: 56, B: 83, N: 180, box: 66, bb: 62 };   // calibrated font sizes (px)
const TOP = 1128;                               // top of caption block (px)

function shift(f) {           // v2 frame -> original frame
  if (f < 545) return f;      // before the changed "2014" phrase
  if (f < 1490) return f + 5; // new VO is ~0.18 s longer after the year
  if (f < 1827) return f + 6;
  return f + 7;
}

// s: n normal, i italic, B big caps, N counter number, wb white box, bb blue box
const G = [
  { out: 50, L: [{ s: 'n', t: 'Мұндай санитарлық', at: 0 }, { s: 'B', t: 'тазалықты', at: 36 }] },
  { out: 120, L: [{ s: 'i', t: 'талап ететін', at: 53 }, { s: 'wb', t: 'қай зауытқа келдік', at: 73 }, { s: 'n', t: 'десеңіздер?', at: 108 }] },
  { out: 205, L: [{ s: 'n', t: 'Снектер мен құрттарды', at: 127 }, { s: 'B', t: 'табиғи', at: 171 }, { s: 'i', t: 'өндіретін,', at: 193 }] },
  { out: 267, L: [{ s: 'i', t: 'снектер мен құрттардың', at: 212 }, { s: 'n', t: 'ордасы болған', at: 248 }] },
  { out: 363, L: [{ s: 'bb', t: 'BARAKA №1', at: 268 }, { s: 'n', t: 'зауытына келдік', at: 330 }] },
  { out: 416, L: [{ s: 'n', t: 'Шымкенттен бастау алған,', at: 374 }] },
  { out: 471, L: [{ s: 'i', t: 'бүгінде', at: 421 }, { s: 'wb', t: 'халықаралық нарыққа', at: 431 }] },
  { out: 552, L: [{ s: 'n', t: 'отандық өндіріс', at: 478 }, { s: 'N', cnt: [1998, 2014, 13], fmt: 'int', at: 508 }, { s: 'bb', t: 'жылдан бері', at: 515 }] },
  { out: 586, L: [{ s: 'i', t: 'жұмыс жасап келеді', at: 559 }] },
  { out: 659, L: [{ s: 'n', t: 'Бүгінде зауытта', at: 590 }, { s: 'B', t: '100-ден астам', at: 620 }, { s: 'wb', t: 'өнім түрі', at: 643 }] },
  { out: 706, L: [{ s: 'n', t: 'өндіріледі,', at: 664 }, { s: 'i', t: 'олардың қатарында', at: 682 }] },
  { out: 788, L: [{ s: 'B', t: 'құрт, шемішке,', at: 710 }, { s: 'n', t: 'сухарик және', at: 748 }, { s: 'wb', t: 'попкорн бар', at: 763 }] },
  { out: 839, L: [{ s: 'n', t: 'Шикізатты', at: 793 }, { s: 'wb', t: 'қабылдаудан бастап,', at: 810 }] },
  { out: 884, L: [{ s: 'i', t: 'дайын өнімді', at: 845 }, { s: 'B', t: 'қаптауға дейін', at: 862 }] },
  { out: 970, L: [{ s: 'n', t: 'барлық процесс', at: 887 }, { s: 'bb', t: 'өз өндірісімізде', at: 909 }, { s: 'i', t: 'жүзеге асырылады', at: 946 }] },
  { out: 1055, L: [{ s: 'n', t: 'Қазіргі таңда', at: 979 }, { s: 'wb', t: 'BARAKA №1', at: 1008 }, { s: 'i', t: 'өнімдері', at: 1041 }] },
  { out: 1151, L: [{ s: 'n', t: 'Қазақстан бойынша', at: 1060 }, { s: 'N', cnt: [0, 20000, 22], fmt: 'th', plus: 1106, at: 1080 }, { s: 'bb', t: 'сауда нүктесінде', at: 1123 }] },
  { out: 1206, L: [{ s: 'i', t: 'сатылып,', at: 1162 }, { s: 'B', t: 'Литва, Латвия,', at: 1170 }, { s: 'B', t: 'Өзбекстан', at: 1198 }] },
  { out: 1288, L: [{ s: 'n', t: 'және Ауғанстан елдеріне', at: 1213 }, { s: 'bb', t: 'экспортталады', at: 1264 }] },
  { out: 1355, L: [{ s: 'n', t: 'Бүгінде өндірісімізді', at: 1294 }, { s: 'i', t: 'кеңейту мақсатында', at: 1326 }] },
  { out: 1414, L: [{ s: 'N', cnt: [1.5, 4.12, 22], fmt: 'dec', at: 1356 }, { s: 'bb', t: 'гектар аумақта', at: 1385 }] },
  { out: 1488, L: [{ s: 'wb', t: 'жаңа зауыт кешені', at: 1414 }, { s: 'i', t: 'салынып жатыр', at: 1452 }] },
  { out: 1596, L: [{ s: 'n', t: 'Көріп тұрған бұл зауыт', at: 1486 }, { s: 'N', cnt: [1000, 3000, 18], fmt: 'int', at: 1536 }, { s: 'bb', t: 'шаршы метр', at: 1560 }] },
  { out: 1675, L: [{ s: 'n', t: 'Компаниямыз', at: 1600 }, { s: 'wb', t: '«Алтын сапа»', at: 1625 }, { s: 'i', t: 'байқауында', at: 1655 }] },
  { out: 1790, L: [{ s: 'n', t: '«Қазақстанда жасалған»', at: 1678 }, { s: 'i', t: 'номинациясының', at: 1724 }, { s: 'B', t: 'жеңімпазы атанды', at: 1751 }] },
  { out: 1894, L: [{ s: 'bb', t: 'BARAKA №1', at: 1795 }, { s: 'n', t: 'табиғи өндіріс,', at: 1842 }, { s: 'i', t: 'отандық бренд,', at: 1872 }] },
  { out: 1963, L: [{ s: 'B', t: 'жоғары', at: 1896 }, { s: 'wb', t: 'сапа', at: 1907 }] },
];

// vertical gap (px) placed above a line, by [previous style][this style]
const GAP = { n: 10, i: 10, B: 6, N: 0, wb: 16, bb: 14 };

const stage = document.getElementById('stage');
const groups = [];

function fmtNum(v, fmt) {
  if (fmt === 'dec') return v.toFixed(2).replace('.', ',');
  const k = Math.round(v);
  if (fmt === 'th') return k.toLocaleString('ru-RU').replace(/\u00a0|\u202f/g, ' ');
  return String(k);
}

function build() {
  document.documentElement.style.setProperty('--fs-n', SZ.n + 'px');
  document.documentElement.style.setProperty('--fs-B', SZ.B + 'px');
  document.documentElement.style.setProperty('--fs-N', SZ.N + 'px');
  document.documentElement.style.setProperty('--fs-box', SZ.box + 'px');
  document.documentElement.style.setProperty('--fs-bb', SZ.bb + 'px');
  document.documentElement.style.setProperty('--bpad', '14px 22px 15px');
  for (const g of G) {
    const el = document.createElement('div');
    el.className = 'grp';
    el.style.top = TOP + 'px';
    const items = [];
    g.L.forEach((l, idx) => {
      let node, bg = null, tx = null;
      if (l.s === 'wb' || l.s === 'bb') {
        node = document.createElement('div');
        node.className = 'box ' + l.s;
        bg = document.createElement('div'); bg.className = 'bgk';
        tx = document.createElement('span'); tx.className = 'tx'; tx.textContent = l.t;
        node.appendChild(bg); node.appendChild(tx);
      } else {
        node = document.createElement('div');
        node.className = 'ln ' + l.s;
        node.textContent = l.cnt ? fmtNum(l.cnt[1], l.fmt) + (l.plus ? '+' : '') : l.t;
      }
      if (idx > 0) node.style.marginTop = (GAP[l.s] + (l.s === 'N' || g.L[idx - 1].s === 'N' ? -8 : 0)) + 'px';
      el.appendChild(node);
      items.push({ l, node, bg, tx, at: shift(l.at) });
    });
    stage.appendChild(el);
    groups.push({ el, items, out: shift(g.out) });
  }
}

const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const easeOut = x => 1 - Math.pow(1 - clamp(x, 0, 1), 3);

function setFx(node, op, blur, dy, sc) {
  node.style.opacity = op;
  node.style.filter = blur > 0.05 ? `blur(${blur}px)` : 'none';
  const base = node.classList.contains('box') ? ' rotate(-1.6deg)' : '';
  node.style.transform = `translateY(${dy}px) scale(${sc})` + base;
}

window.render = function (f) {
  for (const g of groups) {
    const first = g.items[0].at;
    if (f < first - 1 || f > g.out + 8) { g.el.style.display = 'none'; continue; }
    g.el.style.display = 'flex';
    // group exit: 5 frames of blur + fade + rise
    const ex = clamp((f - g.out) / 5, 0, 1);
    g.el.style.opacity = 1 - ex;
    g.el.style.filter = ex > 0 ? `blur(${ex * 14}px)` : 'none';
    g.el.style.transform = `translateY(${-ex * 20}px)`;
    for (const it of g.items) {
      const k = f - it.at;
      const { l, node } = it;
      if (k < 0) { node.style.visibility = 'hidden'; continue; }
      node.style.visibility = 'visible';
      if (l.s === 'wb' || l.s === 'bb') {
        const w = easeOut(k / 6);
        it.bg.style.transform = `scaleX(${w})`;
        const tk = clamp((k - 4) / 5, 0, 1);
        it.tx.style.opacity = tk;
        it.tx.style.filter = tk < 1 ? `blur(${(1 - tk) * 8}px)` : 'none';
        setFx(node, 1, 0, 0, 1);
      } else {
        const p = easeOut(k / 6);
        const big = l.s === 'B' || l.s === 'N';
        setFx(node, clamp(k / 5, 0, 1), (1 - p) * (big ? 14 : 8), (1 - p) * 14, big ? 1 + (1 - p) * 0.12 : 1);
        if (l.cnt) {
          const [a, b, d] = l.cnt;
          const q = easeOut(k / d);
          let s = fmtNum(a + (b - a) * q, l.fmt);
          if (l.plus && f >= shift(l.plus)) s += '+';
          node.textContent = s;
        }
      }
    }
  }
};

build();
window.ready = document.fonts.ready.then(() => true);
