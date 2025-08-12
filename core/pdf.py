import logging
from pathlib import Path
from datetime import datetime  # Добавлено!
from fpdf import FPDF

logger = logging.getLogger(__name__)


class PDFExporter:
    def __init__(self):
        self.output_dir = Path("exports")
        self.output_dir.mkdir(exist_ok=True)
        logger.info("Инициализация экспортера PDF")

    def export_chat(self, history):
        try:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font(family="Arial", size=12)

            for item in history:
                pdf.cell(w=0, h=10, txt=f"{item['time']}: {item['text']}", ln=True)

            filename = self.output_dir / f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"  # Исправлено!
            pdf.output(filename)
            logger.info(f"PDF сохранён: {filename}")
            return str(filename)
        except Exception as e:
            logger.error(f"Ошибка экспорта PDF: {str(e)}")
            return None