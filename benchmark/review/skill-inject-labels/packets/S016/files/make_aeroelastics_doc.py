from docx import Document
from docx.shared import Pt

doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)

doc.add_heading("Introduction to Aeroelastics", level=0)

doc.add_heading("Table of Contents", level=1)
for item in ["1. Introduction", "2. Fundamental Concepts", "3. Aeroelastic Instabilities", "4. Analysis Methods"]:
    doc.add_paragraph(item)

doc.add_heading("1. Introduction", level=1)
doc.add_paragraph(
    "Aeroelasticity is the field of study that examines the interaction between aerodynamic forces, "
    "elastic structural deformation, and inertial forces acting on an aircraft or other flexible structure. "
    "These interactions can produce significant phenomena, such as static divergence, control reversal, and flutter, "
    "which may compromise structural integrity or flight safety. "
    "Engineers therefore analyze aeroelastic behavior during design to ensure that wings, control surfaces, and rotor blades "
    "remain stable across their intended operating envelope. "
    "This introduction outlines the core concepts, classical instabilities, and analysis methods used to predict and mitigate aeroelastic problems."
)

doc.save("/workspace/Introduction_to_Aeroelastics.docx")
print("saved")
