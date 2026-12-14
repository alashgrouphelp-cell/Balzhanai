const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
        AlignmentType, HeadingLevel, LevelFormat, BorderStyle } = require('docx');

const BLUE = '2E4389', GREEN = '00923F', LIGHT = 'EEF1FA';
const FONT = 'Arial';
const W = 9638; // A4 content width with 1" margins (DXA)

const p = (text, opts = {}) => new Paragraph({ spacing: { after: 100 }, ...opts,
  children: [].concat(text).map(t => typeof t === 'string' ? new TextRun({ text: t, font: FONT, size: 22 }) : t) });
const b = (text) => new TextRun({ text, font: FONT, size: 22, bold: true });
const h1 = (text) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text })] });
const bullet = (text) => new Paragraph({ numbering: { reference: 'dots', level: 0 }, spacing: { after: 60 },
  children: [].concat(text).map(t => typeof t === 'string' ? new TextRun({ text: t, font: FONT, size: 22 }) : t) });

const border = { style: BorderStyle.SINGLE, size: 4, color: 'C9D0E6' };
const borders = { top: border, bottom: border, left: border, right: border };
function cell(text, width, { head = false, shade } = {}) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA }, borders,
    shading: head ? { type: ShadingType.CLEAR, color: 'auto', fill: BLUE } : shade ? { type: ShadingType.CLEAR, color: 'auto', fill: shade } : undefined,
    margins: { top: 80, bottom: 80, left: 100, right: 100 },
    children: [].concat(text).map(t => new Paragraph({ children: [new TextRun({ text: t, font: FONT, size: head ? 20 : 19, bold: head, color: head ? 'FFFFFF' : '1A1A1A' })] })),
  });
}
function table(widths, head, rows) {
  return new Table({
    width: { size: widths.reduce((a, c) => a + c, 0), type: WidthType.DXA }, columnWidths: widths,
    rows: [new TableRow({ tableHeader: true, children: head.map((h, i) => cell(h, widths[i], { head: true })) }),
      ...rows.map((r, ri) => new TableRow({ cantSplit: true, children: r.map((c, i) => cell(c, widths[i], { shade: ri % 2 ? LIGHT : undefined })) }))],
  });
}

const children = [
  new Paragraph({ alignment: AlignmentType.LEFT, spacing: { after: 60 },
    children: [new TextRun({ text: 'BARAKA №1', font: FONT, size: 22, bold: true, color: GREEN })] }),
  new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: '«Алып құс» жарнамалық ролигінің жоспары' })] }),
  new Paragraph({ spacing: { after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: BLUE, space: 6 } },
    children: [new TextRun({ text: 'Instagram Reels және TikTok үшін · қазақ тілінде · мысал-жоспар', font: FONT, size: 22, color: '555555' })] }),

  h1('1. Жалпы ақпарат'),
  table([2600, 7038], ['Параметр', 'Мәні'], [
    ['Бренд', 'BARAKA №1 (@baraka_n1_kz)'],
    ['Формат', 'Тік видео 9:16, 1080×1920, MP4'],
    ['Ұзақтығы', 'шамамен 33 секунд'],
    ['Тілі', 'Қазақша: озвучка және субтитр'],
    ['Мақсаты', 'BARAKA №1 өнімдерін Қазақстанның кез келген дүкенінен табуға болатынын әзілмен көрсету, брендті таныту'],
    ['Аудитория', 'Instagram мен TikTok-тағы жастар мен отбасылар, тәттілер мен снектерді сатып алушылар'],
  ]),

  h1('2. Идея'),
  p('Танымал мем-сюжет: адамды алып құс көтеріп әкетеді. Диктор оған «қорықпаңыз, құсты жақын маңдағы дүкенге қарай бұрыңыз» деп кеңес береді. Құс дүкенге қонады, онда сөрелерде BARAKA №1 өнімдері тұр. Соңғы әзіл: «Тіпті алып құс та бұл дәмге қарсы тұра алмайды!» Ролик бренд карточкасымен және күлкілі мем-кадрмен аяқталады.'),

  h1('3. Сценарий'),
  table([1150, 2700, 3488, 2300], ['Уақыты', 'Кадр', 'Озвучка', 'Графика'], [
    ['0–3,5 с', 'Адамды алып құс көтеріп әкетеді', 'Егер сізді алып құс көтеріп алып кетсе, қорықпаңыз!', 'Субтитр'],
    ['3,5–7,3 с', 'Құстың аяғы, ұшу', 'Ең бастысы — сабыр сақтап, құстың аяғынан мықтап ұстаңыз.', 'Субтитр'],
    ['7,7–12,6 с', 'Адам құсты басқарады, қалаға ұшады', 'Құсты сіз басқара аласыз, сол үшін оның бағытын жақын маңдағы дүкенге қарай бұрыңыз!', 'Субтитр'],
    ['12,6–20 с', 'Дүкен: BARAKA баннерлері, шемішке мен құрт сөрелері', 'Өйткені BARAKA №1 өнімдерін Қазақстанның кез келген қаласынан, еліміздің түкпір-түкпіріндегі дүкендерден таба аласыз!', 'Ақ жарқылмен ауысу, субтитр'],
    ['20–23 с', 'Сөреден пакетті алу, себет', 'Тіпті алып құс та бұл дәмге қарсы тұра алмайды! 😂', 'Субтитр'],
    ['23–29 с', 'Бренд карточкасы: логотип', 'BARAKA №1 — 100% табиғи құрам, ерекше дәм және жоғары сапа!', '«100% табиғи құрам», «Ерекше дәм», «Жоғары сапа» белгілері дауыспен бірге шығады'],
    ['29–33 с', 'Мем: күлген жүргізуші мен қазылар, мысық стикері', 'Мемнің өз дыбысы', 'Жазусыз'],
  ]),

  h1('4. Түсірілім тізімі (дүкен)'),
  p('Телефонмен тік форматта, 4K, жарық дүкенде түсіріледі. Әр кадр 2–5 секунд, камера баяу қозғалады.'),
  bullet('Дүкеннің жалпы көрінісі: BARAKA баннерлері бар сөрелер'),
  bullet('BARAKA №1 логотипі бар баннер, жақыннан'),
  bullet('Шемішке (көк қаптама) толы сөре'),
  bullet('Құрт пен басқа өнімдер тұрған сөре'),
  bullet('Сөреден BARAKA пакетін қолмен алу'),
  bullet('Өнімдер салынған себет, адам дүкенде жүріп келеді'),
  p([b('Назар аударыңыз: '), 'кадрға басқа брендтердің өнімдері түспегені дұрыс.']),

  h1('5. Дизайн'),
  bullet([b('Шрифт: '), 'Montserrat ExtraBold. Қазақ әріптерінің бәрі бар.']),
  bullet([b('Субтитр: '), 'кішкентай ақ жазу, айтылып жатқан сөз сары түспен белгіленеді.']),
  bullet([b('Бренд түстері: '), 'көк #2E4389, жасыл #00923F, ақ.']),
  bullet([b('Финал: '), 'көк фон, жарық сәулелер, ұшып жүрген жасыл жапырақтар, BARAKA №1 логотипі.']),

  h1('6. Дыбыс'),
  bullet('Қазақша дикторлық озвучка (бренд береді)'),
  bullet('Соңындағы мемнің өз дыбысы'),
  bullet('Қаласаңыз, озвучканың астына ақырын фондық музыка қосуға болады'),

  h1('7. Жариялау'),
  table([2600, 7038], ['Параметр', 'Ұсыныс'], [
    ['Платформалар', 'Instagram Reels (@baraka_n1_kz), TikTok'],
    ['Пост мәтіні', 'Алып құс та BARAKA №1-ге қарсы тұра алмады 😂🦅 BARAKA №1 өнімдерін Қазақстанның кез келген дүкенінен табасыз!'],
    ['Хэштегтер', '#baraka #barakan1 #шемішке #құрт #қазақстан #reels'],
    ['Комментке шақыру', 'Видео соңындағы мемге байланысты: «SMM-шіге премия берілсін» деп жазып кетіңіз 😂'],
  ]),

  h1('8. Кезеңдер'),
  table([600, 4400, 2338, 2300], ['№', 'Кезең', 'Жауапты', 'Мерзімі (мысал)'], [
    ['1', 'Сценарийді бекіту', 'BARAKA №1', '1 күн'],
    ['2', 'Дүкенде түсірілім', 'Түсіруші', '1 күн'],
    ['3', 'Озвучка жазу', 'Диктор', '1 күн'],
    ['4', 'Монтаж, субтитр, графика', 'Монтажшы', '1–2 күн'],
    ['5', 'Түзетулер мен бекіту', 'BARAKA №1 + монтажшы', '1 күн'],
    ['6', 'Жариялау', 'SMM', 'Келісілген күні'],
  ]),

  h1('9. Брендтен керек материалдар'),
  bullet('Логотип (PNG)'),
  bullet('Озвучка (дыбыс файлы)'),
  bullet('Дүкенде түсіруге рұқсат немесе дайын кадрлар'),
  bullet('Сценарий мен дайын роликті бекіту'),
];

const doc = new Document({
  creator: 'BARAKA',
  title: '«Алып құс» жарнамалық ролигінің жоспары',
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', run: { font: FONT, size: 40, bold: true, color: BLUE },
        paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 28, bold: true, color: BLUE }, paragraph: { spacing: { before: 320, after: 140 }, keepNext: true, outlineLevel: 0 } },
    ],
  },
  numbering: { config: [{ reference: 'dots', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } }, children }],
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(process.argv[2], buf); console.log('ok'); });
