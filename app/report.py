from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_pdf(summary_text, chart_path, output_path="reports/daily_report.pdf"):
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # Add title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "Daily Financial Market Report")

    # Add summary text
    c.setFont("Helvetica", 12)
    text_object = c.beginText(50, height - 100)
    for line in summary_text.split("\n"):
        text_object.textLine(line)
    c.drawText(text_object)

    # Add chart image if exists
    try:
        c.drawImage(chart_path, 50, 200, width=500, height=250)
    except Exception as e:
        print(f"Could not add chart: {e}")

    c.showPage()
    c.save()
