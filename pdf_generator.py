from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

def generate_pdf(result):

    os.makedirs("reports", exist_ok=True)
    file_path = "reports/code_report.pdf"

    c = canvas.Canvas(file_path, pagesize=letter)

    y = 750
    c.drawString(50, y, "AI Code Review Report")
    y -= 40

    for key in [
        "analysis",
        "bugs",
        "security",
        "optimization",
        "quality",
        "testcases",
        "suggestions",
        "report"
    ]:

        c.drawString(50, y, f"{key.upper()}:")
        y -= 20

        text = str(result.get(key, ""))[:800]

        for line in text.split("\n")[:20]:
            c.drawString(60, y, line[:100])
            y -= 15

        y -= 20

    c.save()
    return file_path