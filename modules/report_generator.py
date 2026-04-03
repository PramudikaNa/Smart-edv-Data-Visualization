from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf_report(filename, summary, insights, corr_insights):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Smart EDV Report", styles['Title']))
    content.append(Spacer(1, 12))

    content.append(Paragraph("Summary:", styles['Heading2']))
    content.append(Paragraph(summary, styles['Normal']))
    content.append(Spacer(1, 12))

    content.append(Paragraph("Insights:", styles['Heading2']))
    content.append(Paragraph(insights, styles['Normal']))
    content.append(Spacer(1, 12))

    content.append(Paragraph("Correlation Insights:", styles['Heading2']))

    for ins in corr_insights:
        content.append(Paragraph(ins, styles['Normal']))
        content.append(Spacer(1, 6))

    doc.build(content)