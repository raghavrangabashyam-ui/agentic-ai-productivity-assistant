from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime


def create_pdf(goal, plan, schedule, insights):

    filename = "AgenticAI_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>Agentic AI Productivity Report</b>", styles["Title"])
    )

    story.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        )
    )

    story.append(Paragraph("<br/><br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Goal Analysis</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(goal.replace("\n", "<br/>"), styles["BodyText"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Task Plan</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(plan.replace("\n", "<br/>"), styles["BodyText"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>Daily Schedule</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(schedule.replace("\n", "<br/>"), styles["BodyText"])
    )

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(
        Paragraph("<b>AI Insights</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(insights.replace("\n", "<br/>"), styles["BodyText"])
    )

    doc.build(story)

    return filename