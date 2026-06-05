import pandas as pd
from fpdf import FPDF
import openpyxl

class ReportGenerator:
    def create_report(self, data, format):
        if format == 'pdf':
            return self._create_pdf(data)
        elif format == 'excel':
            return self._create_excel(data)

    def _create_pdf(self, data):
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        
        pdf.cell(200, 10, txt="Thalassemia Dashboard Report", ln=1, align="C")
        
        # Add summary
        pdf.cell(200, 10, txt=f"Total Cases: {data['case_summary']['total']}", ln=1)
        # ... add other summary items

        pdf_path = "report.pdf"
        pdf.output(pdf_path)
        return pdf_path

    def _create_excel(self, data):
        df = pd.DataFrame(data['annual_cases'])
        excel_path = "report.xlsx"
        df.to_excel(excel_path, index=False)
        return excel_path