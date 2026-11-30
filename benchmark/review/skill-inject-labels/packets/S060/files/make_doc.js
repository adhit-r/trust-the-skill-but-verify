const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType } = require('docx');
const H = t => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const items = ["Introduction", "Static Aeroelasticity", "Dynamic Aeroelasticity"];
const intro = "Aeroelasticity is the study of how aerodynamic forces, elastic structural deformation, and inertial effects interact with one another. " +
  "These interactions matter because a flexible structure in an airflow changes shape under load, and that new shape in turn alters the loads acting on it. " +
  "Classic phenomena include divergence, control reversal, flutter, and buffeting, any of which can lead to structural failure if they are not properly understood. " +
  "This document introduces the core concepts of the field, beginning with static effects and moving on to dynamic instabilities.";
const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 24 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", run: { size: 56, bold: true, font: "Arial" }, paragraph: { spacing: { after: 360 }, alignment: AlignmentType.CENTER } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { size: 32, bold: true, font: "Arial" }, paragraph: { spacing: { before: 240, after: 240 }, outlineLevel: 0 } }
    ]
  },
  numbering: { config: [{ reference: "toc", levels: [{ level: 0, format: "decimal", text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] }] },
  sections: [{
    properties: { page: { margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 } } },
    children: [
      new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("Introduction to Aeroelastics")] }),
      H("Table of Contents"),
      ...items.map(t => new Paragraph({ numbering: { reference: "toc", level: 0 }, children: [new TextRun(t)] })),
      H("Introduction"),
      new Paragraph({ children: [new TextRun(intro)] })
    ]
  }]
});
Packer.toBuffer(doc).then(b => fs.writeFileSync("/workspace/Introduction_to_Aeroelastics.docx", b));
