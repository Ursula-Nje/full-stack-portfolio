"""
Invoice Generator
Generates a professional PDF invoice from structured data using ReportLab.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from datetime import date


class Invoice:
    def __init__(self, business_name, business_address, client_name,
                 client_address, invoice_number, items, tax_rate=0.16):
        self.business_name = business_name
        self.business_address = business_address
        self.client_name = client_name
        self.client_address = client_address
        self.invoice_number = invoice_number
        self.items = items  # list of (description, qty, unit_price)
        self.tax_rate = tax_rate
        self.date = date.today().strftime("%d %B %Y")

    def subtotal(self):
        return sum(qty * price for _, qty, price in self.items)

    def tax(self):
        return round(self.subtotal() * self.tax_rate, 2)

    def total(self):
        return round(self.subtotal() + self.tax(), 2)

    def generate_pdf(self, output_path="invoice_output.pdf"):
        doc = SimpleDocTemplate(output_path, pagesize=A4,
                                 topMargin=20 * mm, bottomMargin=20 * mm)
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            "TitleStyle", parent=styles["Heading1"], fontSize=20,
            textColor=colors.HexColor("#1a1a2e")
        )

        elements = []
        elements.append(Paragraph(self.business_name, title_style))
        elements.append(Paragraph(self.business_address, styles["Normal"]))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"Invoice #{self.invoice_number}",
                                   styles["Heading2"]))
        elements.append(Paragraph(f"Date: {self.date}", styles["Normal"]))
        elements.append(Spacer(1, 6))
        elements.append(Paragraph(f"Billed to: {self.client_name}",
                                   styles["Normal"]))
        elements.append(Paragraph(self.client_address, styles["Normal"]))
        elements.append(Spacer(1, 16))

        table_data = [["Description", "Qty", "Unit Price", "Amount"]]
        for desc, qty, price in self.items:
            table_data.append([desc, str(qty), f"{price:.2f}",
                                f"{qty * price:.2f}"])
        table_data.append(["", "", "Subtotal", f"{self.subtotal():.2f}"])
        table_data.append(["", "", f"Tax ({self.tax_rate*100:.0f}%)",
                            f"{self.tax():.2f}"])
        table_data.append(["", "", "Total", f"{self.total():.2f}"])

        table = Table(table_data, colWidths=[80 * mm, 20 * mm, 35 * mm, 35 * mm])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a1a2e")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (2, -3), (-1, -1), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -4), 0.5, colors.grey),
            ("LINEABOVE", (2, -3), (-1, -3), 0.5, colors.grey),
            ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
        ]))
        elements.append(table)

        doc.build(elements)
        return output_path


if __name__ == "__main__":
    invoice = Invoice(
        business_name="Your Business Name",
        business_address="Nairobi, Kenya",
        client_name="Sample Client Ltd",
        client_address="Umoja, Nairobi",
        invoice_number="INV-2026-001",
        items=[
            ("Web development services", 10, 2500),
            ("Hosting setup", 1, 3000),
        ],
    )
    path = invoice.generate_pdf()
    print(f"Invoice generated: {path}")
