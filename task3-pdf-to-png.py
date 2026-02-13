import fitz

doc = fitz.open(r"C:\Users\E Nagamani\Downloads\sample.pdf")

for i, page in enumerate(doc):
    pix = page.get_pixmap()
    pix.save(f"page_{i+1}.png")

doc.close()
