const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
        AlignmentType, HeadingLevel, LevelFormat, BorderStyle, ExternalHyperlink } = require('docx');

const BLUE = '2E4389', GREEN = '00923F', LIGHT = 'EEF1FA', FONT = 'Arial';
const border = { style: BorderStyle.SINGLE, size: 4, color: 'C9D0E6' };
const borders = { top: border, bottom: border, left: border, right: border };
const run = (text, o = {}) => new TextRun({ text, font: FONT, size: 22, ...o });
function cell(text, width, { head = false, shade, bold = false } = {}) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA }, borders,
    shading: head ? { type: ShadingType.CLEAR, color: 'auto', fill: BLUE } : shade ? { type: ShadingType.CLEAR, color: 'auto', fill: shade } : undefined,
    margins: { top: 110, bottom: 110, left: 120, right: 120 },
    children: [].concat(text).map(t => new Paragraph({ children: [run(t, { size: head ? 21 : 22, bold: head || bold, color: head ? 'FFFFFF' : '1A1A1A' })] })),
  });
}
const W = [2900, 6738];
const rows = [
  ['Бүгін, дүйсенбі (14.12)', ['Завод туралы видеоның монтажы жасалып жатыр.', 'Дайын болған соң алдын ала топқа (группаға) жіберіледі.']],
  ['Сейсенбі (15.12)', ['Завод туралы видео жарияланады.']],
  ['Бейсенбі (17.12)', ['Завод туралы видео жарияланады.']],
  ['Осы апта', ['Жаңа өнімдер (продукция) түсіріледі.']],
];
const link = (url, n) => new Paragraph({ numbering: { reference: 'nums', level: 0 }, spacing: { after: 100 },
  children: [run(`Референс ${n}: `, { bold: true }), new ExternalHyperlink({ link: url, children: [run(url, { color: '1F5FBF', underline: {} , size: 20})] })] });

const doc = new Document({
  title: 'Апталық жоспар',
  styles: {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', next: 'Normal', run: { font: FONT, size: 40, bold: true, color: BLUE }, paragraph: { spacing: { before: 0, after: 80 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, run: { font: FONT, size: 28, bold: true, color: BLUE }, paragraph: { spacing: { before: 320, after: 140 }, keepNext: true, outlineLevel: 0 } },
    ],
  },
  numbering: { config: [{ reference: 'nums', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] }] },
  sections: [{ properties: { page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } }, children: [
    new Paragraph({ spacing: { after: 60 }, children: [run('BARAKA №1', { bold: true, color: GREEN })] }),
    new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun({ text: 'Апталық жоспар' })] }),
    new Paragraph({ spacing: { after: 240 }, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: BLUE, space: 6 } },
      children: [run('14–20 желтоқсан 2026', { color: '555555' })] }),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: 'Жұмыс жоспары' })] }),
    new Table({ width: { size: 9638, type: WidthType.DXA }, columnWidths: W, rows: [
      new TableRow({ tableHeader: true, children: [cell('Күні', W[0], { head: true }), cell('Не істеледі', W[1], { head: true })] }),
      ...rows.map((r, i) => new TableRow({ cantSplit: true, children: [cell(r[0], W[0], { bold: true, shade: i % 2 ? LIGHT : undefined }), cell(r[1], W[1], { shade: i % 2 ? LIGHT : undefined })] })),
    ] }),
    new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: 'Референстер' })] }),
    link('https://www.instagram.com/reel/DfmdLRQMLof/?avpt=MWlyaHB0bmVuYXZ3eg==', 1),
    link('https://www.instagram.com/reel/DVyLS5ziKTt/?hvrq=aWRjeXQzMWUydWk5', 2),
  ] }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(process.argv[2], b); console.log('ok'); });
