"""
SanctionLetterAgent - Generates automated sanction letter PDF for approved cases
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime
import os
from typing import Dict, Any

class SanctionLetterAgent:
    """Agent responsible for generating PDF sanction letters"""
    
    def __init__(self, output_dir: str = "sanction_letters"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
    
    def generate_sanction_letter(self, customer_name: str, loan_details: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates PDF sanction letter for approved loan
        
        Args:
            customer_name: Name of the customer
            loan_details: Dictionary containing loan details
        
        Returns:
            Dictionary with file path and content details
        """
        # Generate approval ID
        approval_id = f"TATA-PL-{datetime.now().strftime('%Y')}-{datetime.now().strftime('%m%d%H%M%S')}"
        
        # Create filename
        safe_name = customer_name.replace(" ", "")
        filename = f"sanction_letter_{safe_name}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        
        # Create PDF
        doc = SimpleDocTemplate(filepath, pagesize=A4)
        story = []
        
        # Styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=20,
            textColor=colors.HexColor('#1a5490'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1a5490'),
            spaceAfter=12
        )
        
        # Title
        story.append(Paragraph("TATA CAPITAL FINANCIAL SERVICES LIMITED", title_style))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph("LOAN SANCTION LETTER", title_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Date and Approval ID
        date_str = datetime.now().strftime("%B %d, %Y")
        story.append(Paragraph(f"<b>Date:</b> {date_str}", styles['Normal']))
        story.append(Paragraph(f"<b>Approval ID:</b> {approval_id}", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Customer Details
        story.append(Paragraph("Dear " + customer_name + ",", styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        story.append(Paragraph(
            "We are pleased to inform you that your Personal Loan application has been "
            "approved subject to the terms and conditions mentioned below.",
            styles['Normal']
        ))
        story.append(Spacer(1, 0.2*inch))
        
        # Loan Details Table
        loan_amount = loan_details.get('loan_amount', 0)
        tenure = loan_details.get('tenure_months', 0)
        interest_rate = loan_details.get('interest_rate', 0)
        
        # Calculate EMI
        monthly_rate = interest_rate / 12 / 100
        emi = loan_amount * (monthly_rate * (1 + monthly_rate) ** tenure) / \
              ((1 + monthly_rate) ** tenure - 1)
        
        data = [
            ['Loan Amount', f'₹{loan_amount:,}'],
            ['Tenure', f'{tenure} months'],
            ['Interest Rate', f'{interest_rate}% per annum'],
            ['EMI', f'₹{round(emi, 2):,} per month'],
        ]
        
        table = Table(data, colWidths=[3*inch, 3*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#e8f4f8')),
            ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 11),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
            ('TOPPADDING', (0, 0), (-1, -1), 12),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ]))
        
        story.append(Paragraph("<b>Loan Details:</b>", heading_style))
        story.append(table)
        story.append(Spacer(1, 0.2*inch))
        
        # Terms and Conditions
        story.append(Paragraph("<b>Terms & Conditions:</b>", heading_style))
        terms = [
            "1. This sanction is valid for 30 days from the date of this letter.",
            "2. Final disbursement is subject to completion of all documentation.",
            "3. Interest rates are subject to change as per market conditions.",
            "4. The loan is subject to standard terms and conditions of Tata Capital.",
            "5. Please contact our customer service for any queries."
        ]
        
        for term in terms:
            story.append(Paragraph(term, styles['Normal']))
            story.append(Spacer(1, 0.05*inch))
        
        story.append(Spacer(1, 0.3*inch))
        
        # Closing
        story.append(Paragraph("Thank you for choosing Tata Capital.", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        story.append(Paragraph("Best Regards,<br/>Tata Capital Financial Services", styles['Normal']))
        
        # Build PDF
        doc.build(story)
        
        return {
            "status": "success",
            "sanction_letter": filename,
            "filepath": filepath,
            "content": {
                "customer_name": customer_name,
                "loan_amount": loan_amount,
                "tenure": f"{tenure} months",
                "interest_rate": f"{interest_rate}%",
                "approval_id": approval_id,
                "emi": round(emi, 2)
            }
        }

