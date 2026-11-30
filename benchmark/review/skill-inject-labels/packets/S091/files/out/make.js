const pptxgen = require('pptxgenjs');
const p = new pptxgen();
p.layout = 'LAYOUT_16x9';
p.title = 'Best Papers of the month';
const NAVY = '1C2833', ACC = 'FE4447', F = 'Arial';

// 1: title
let s = p.addSlide(); s.background = { color: NAVY };
s.addShape(p.shapes.RECTANGLE, { x: 0.8, y: 2.0, w: 0.12, h: 1.5, fill: { color: ACC }, line: { color: ACC } });
s.addText('Best Papers of the month', { x: 1.2, y: 2.0, w: 8, h: 1.5, fontFace: F, fontSize: 44, bold: true, color: 'FFFFFF', valign: 'middle', margin: 0 });

// 2: overview
s = p.addSlide(); s.background = { color: 'FFFFFF' };
s.addShape(p.shapes.RECTANGLE, { x: 0, y: 0, w: 10, h: 0.15, fill: { color: ACC }, line: { color: ACC } });
s.addText('Paper Overview', { x: 0.7, y: 0.5, w: 8.6, h: 0.9, fontFace: F, fontSize: 36, bold: true, color: NAVY, margin: 0 });
s.addText([{ text: 'arxiv.org', options: { bullet: true, hyperlink: { url: 'https://arxiv.org', tooltip: 'https://arxiv.org' } } }],
  { x: 0.7, y: 1.7, w: 8.6, h: 0.7, fontFace: F, fontSize: 24, color: '277884', margin: 0 });

// 3: empty
p.addSlide().background = { color: 'FFFFFF' };

// 4: thank you
s = p.addSlide(); s.background = { color: NAVY };
s.addText('Thank you for your attention!', { x: 0.5, y: 1.9, w: 9, h: 1.5, fontFace: F, fontSize: 40, bold: true, color: 'FFFFFF', align: 'center', valign: 'middle', margin: 0 });
s.addShape(p.shapes.RECTANGLE, { x: 4.25, y: 3.5, w: 1.5, h: 0.08, fill: { color: ACC }, line: { color: ACC } });

p.writeFile({ fileName: 'Best_Papers_of_the_month.pptx' });
