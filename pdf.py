import os

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

PDF_FOLDER = "output"

PDF_FILE = os.path.join(PDF_FOLDER, "output.pdf")
c = canvas.Canvas(PDF_FILE, pagesize=A4)

os.makedirs(PDF_FOLDER , exist_ok=True)
#=========================================
#TEST BUAT RESIT PDF
#=========================================
width, height = A4
y = height - 50


#==========================================
#header nama company
#==========================================

c.setFont("Helvetica-Bold", 16)
c.drawCentredString(width/2, y, "POWERTECH ELECTRONICS SERVICE CENTER")

c.setFont("Helvetica-Bold", 12)
c.drawRightString(width-50, y, "S00001")#nombor resit

y-= 10


c.setFont("Helvetica-Bold", 8)
c.drawCentredString(width/2, y, "NO 4 JALAN SURIA 67, ")  
y-= 10

c.setFont("Helvetica-Bold", 8)
c.drawCentredString(width/2, y, "BANDAR SERI ALAM, ") 
y-= 10

c.setFont("Helvetica-Bold", 8)
c.drawCentredString(width/2, y, "81750, MASAI, ") 

y-= 10

c.setFont("Helvetica-Bold", 8)
c.drawCentredString(width/2, y, "NO.TEL : 018-7632174")  


#==========================================
#tarikh
#==========================================

c.setFont("Helvetica-Bold", 8)
c.drawRightString(width-50, y, "25/12/1989")

y-= 20




c.setFont("Helvetica-Bold", 8)
c.drawString(50, y, "M/S:"+"I BIN MOHD"+"   ("+"018-7632174"+")")

#===========================================
# jadual            
#===========================================

y-= 20
x=50
table_width = width - 250
row_height = 20   #tinggi row jadual 1


c.rect(x,y-row_height, table_width, row_height, fill=0)  # Header row
c.setFont("Helvetica-Bold", 8)
c.drawString(x + 10,y - row_height + 8, "DESCRIPTION")

c.rect(x,y-row_height, table_width+150, row_height,fill=0) 
c.drawString(x+ table_width+10,y - row_height + 8, "RM" )

y-= row_height
row_height += 80

c.rect(x,y-row_height, table_width,  row_height,fill=0)
c.drawString(x + 10,y -20+ 8, "samsung galaxy s20" )


c.rect(x,y-row_height, table_width+150, row_height,fill=0) 




y-= row_height

c.setFont("Helvetica-Bold", 6)
c.drawString(x+ 10, y -20 + 8, "NOTE : barang yang di perbaiki jika tidak di tuntut dalam masa 30hari atau 1 bulan tidak boleh di tentut kembali" )



c.save()


def buat_pdf(no_resit, nama, telefon, jenama, model, masalah):

    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "Resit Servis")     

    c.save()

    return PDF_FILE




    