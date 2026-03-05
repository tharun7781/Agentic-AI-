from typing import Dict, Any
from .base_agent import BaseAgent
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
import os
from datetime import datetime


class PDFAgent(BaseAgent):

    def __init__(self):
        super().__init__("PDFAgent", "PDF Generator")

        os.makedirs("pdf_outputs", exist_ok=True)

    async def execute(self, task: str, context: Dict[str, Any] = None):

        summary = context.get("summary", "")
        chart_path = context.get("chart_path")

        filename = f"pdf_outputs/report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

        styles = getSampleStyleSheet()

        story = []

        story.append(Paragraph("AI Generated Report", styles["Title"]))

        story.append(Spacer(1, 20))

        story.append(Paragraph(f"<b>Question:</b> {task}", styles["Normal"]))

        story.append(Spacer(1, 20))

        story.append(Paragraph(summary, styles["Normal"]))

        if chart_path and os.path.exists(chart_path):

            story.append(Spacer(1, 20))
            story.append(Paragraph("Data Visualization", styles["Heading2"]))
            story.append(Image(chart_path, width=400, height=200))

        doc = SimpleDocTemplate(filename)

        doc.build(story)

        return {
            "pdf_path": filename,
            "status": "success"
        }