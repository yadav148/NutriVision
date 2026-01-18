from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from datetime import datetime

def generate_pdf(nutrition, score, verdict, messages, filename="report.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph("NutriVision - Health Report", styles["Title"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}", styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"<b>Health Score:</b> {score}/100", styles["Heading2"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph(f"<b>Overall Verdict:</b> {verdict}", styles["Normal"]))
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>Nutrition Table:</b>", styles["Heading2"]))

    data = [["Nutrient", "Value"]] + [[k, str(v)] for k, v in nutrition.items()]

    table = Table(data)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("GRID", (0,0), (-1,-1), 1, colors.black),
    ]))

    story.append(table)
    story.append(Spacer(1, 12))

    story.append(Paragraph("<b>Health Messages:</b>", styles["Heading2"]))
    for msg in messages:
        story.append(Paragraph("- " + msg, styles["Normal"]))

    doc.build(story)
