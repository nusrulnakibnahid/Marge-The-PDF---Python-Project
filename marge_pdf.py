from PyPDF2 import PdfMerger

AllPDF = ["Nusrul Nakib Nahid's CV.pdf", "Certificate - How to write best CV.pdf" ]

OurMerger = PdfMerger()

for NewPDF in AllPDF :
    OurMerger.append(NewPDF)

OurMerger.write("New PDF.pdf")
OurMerger.close()