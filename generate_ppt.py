"""
Generate 5-slide PPT showing journey from chatbot initiation → sanction letter
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from datetime import datetime

def create_presentation():
    """Create 5-slide presentation for Tata Capital BFSI Agentic AI"""
    
    # Create presentation
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Define colors
    tata_blue = RGBColor(26, 84, 144)  # #1a5490
    tata_light_blue = RGBColor(45, 125, 210)  # #2d7dd2
    dark_gray = RGBColor(51, 51, 51)
    light_gray = RGBColor(128, 128, 128)
    
    # Slide 1: Title Slide
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    
    # Background
    background = slide1.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = tata_blue
    
    # Title
    left = Inches(1)
    top = Inches(2)
    width = Inches(8)
    height = Inches(1.5)
    title_box = slide1.shapes.add_textbox(left, top, width, height)
    title_frame = title_box.text_frame
    title_frame.text = "Tata Capital BFSI Agentic AI"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(44)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(255, 255, 255)
    title_para.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    subtitle_top = Inches(3.8)
    subtitle_height = Inches(1)
    subtitle_box = slide1.shapes.add_textbox(left, subtitle_top, width, subtitle_height)
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Personal Loan Sales Chatbot"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(32)
    subtitle_para.font.color.rgb = RGBColor(255, 255, 255)
    subtitle_para.alignment = PP_ALIGN.CENTER
    
    # Date
    date_top = Inches(6)
    date_box = slide1.shapes.add_textbox(left, date_top, width, Inches(0.5))
    date_frame = date_box.text_frame
    date_frame.text = datetime.now().strftime("%B %Y")
    date_para = date_frame.paragraphs[0]
    date_para.font.size = Pt(18)
    date_para.font.color.rgb = RGBColor(200, 200, 200)
    date_para.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Architecture Overview
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title
    title2 = slide2.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title2_frame = title2.text_frame
    title2_frame.text = "Multi-Agent System Architecture"
    title2_para = title2_frame.paragraphs[0]
    title2_para.font.size = Pt(32)
    title2_para.font.bold = True
    title2_para.font.color.rgb = tata_blue
    
    # Content
    content_left = Inches(0.5)
    content_top = Inches(1.2)
    content_width = Inches(9)
    content_height = Inches(5.5)
    content_box = slide2.shapes.add_textbox(content_left, content_top, content_width, content_height)
    content_frame = content_box.text_frame
    content_frame.word_wrap = True
    
    content_text = """MasterAgent (Orchestrator)
  • Engages with customers via chatbot
  • Coordinates all worker agents
  • Manages conversation flow

Worker Agents:
  • SalesAgent: Negotiates loan terms and interest rates
  • VerificationAgent: Performs KYC verification from CRM
  • UnderwritingAgent: Assesses eligibility using credit bureau
  • SanctionLetterAgent: Generates PDF sanction letters

Data Systems:
  • OfferMartServer: Pre-approved loan offers
  • CRMServer: KYC database
  • CreditBureauAPI: Credit scores and limits"""
    
    content_frame.text = content_text
    for para in content_frame.paragraphs:
        para.font.size = Pt(14)
        para.font.color.rgb = dark_gray
        para.space_after = Pt(6)
    
    # Slide 3: Customer Journey Flow
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title
    title3 = slide3.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title3_frame = title3.text_frame
    title3_frame.text = "End-to-End Customer Journey"
    title3_para = title3_frame.paragraphs[0]
    title3_para.font.size = Pt(32)
    title3_para.font.bold = True
    title3_para.font.color.rgb = tata_blue
    
    # Flow steps
    flow_left = Inches(0.5)
    flow_top = Inches(1.2)
    flow_width = Inches(9)
    flow_height = Inches(5.5)
    flow_box = slide3.shapes.add_textbox(flow_left, flow_top, flow_width, flow_height)
    flow_frame = flow_box.text_frame
    flow_frame.word_wrap = True
    
    flow_text = """1️⃣ Customer clicks ad → lands on chatbot
2️⃣ MasterAgent greets and identifies customer (CUST101, CUST102, CUST103)
3️⃣ Collects loan requirements (amount, tenure, purpose)
4️⃣ SalesAgent negotiates offer from OfferMartServer
5️⃣ VerificationAgent validates KYC from CRMServer
6️⃣ UnderwritingAgent checks credit and eligibility from CreditBureauAPI
7️⃣ If approved → SanctionLetterAgent generates PDF
8️⃣ MasterAgent thanks user and closes chat"""
    
    flow_frame.text = flow_text
    for para in flow_frame.paragraphs:
        para.font.size = Pt(16)
        para.font.color.rgb = dark_gray
        para.space_after = Pt(8)
    
    # Slide 4: Decision Logic & Edge Cases
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title
    title4 = slide4.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title4_frame = title4.text_frame
    title4_frame.text = "Underwriting Decision Logic"
    title4_para = title4_frame.paragraphs[0]
    title4_para.font.size = Pt(32)
    title4_para.font.bold = True
    title4_para.font.color.rgb = tata_blue
    
    # Decision rules
    rules_left = Inches(0.5)
    rules_top = Inches(1.2)
    rules_width = Inches(9)
    rules_height = Inches(5.5)
    rules_box = slide4.shapes.add_textbox(rules_left, rules_top, rules_width, rules_height)
    rules_frame = rules_box.text_frame
    rules_frame.word_wrap = True
    
    rules_text = """Decision Rules:
  ✓ If credit_score < 700 → Reject
  ✓ If requested_amount ≤ pre_approved_limit → Approve instantly
  ✓ If requested_amount ≤ 2 × pre_approved_limit → Ask for salary slip
  ✓ Approve only if EMI ≤ 50% of salary
  ✓ Reject if requested_amount > 2 × pre_approved_limit

Edge Cases:
  • Low credit score (<700) → Polite rejection message
  • Loan amount ≤ 2× pre-approved limit → Salary slip upload requested
  • All good → Instant PDF sanction letter generated"""
    
    rules_frame.text = rules_text
    for para in rules_frame.paragraphs:
        para.font.size = Pt(14)
        para.font.color.rgb = dark_gray
        para.space_after = Pt(6)
    
    # Slide 5: Example Journey & Results
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Title
    title5 = slide5.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    title5_frame = title5.text_frame
    title5_frame.text = "Example: Ravi Kumar (CUST101)"
    title5_para = title5_frame.paragraphs[0]
    title5_para.font.size = Pt(32)
    title5_para.font.bold = True
    title5_para.font.color.rgb = tata_blue
    
    # Example journey
    example_left = Inches(0.5)
    example_top = Inches(1.2)
    example_width = Inches(9)
    example_height = Inches(5.5)
    example_box = slide5.shapes.add_textbox(example_left, example_top, example_width, example_height)
    example_frame = example_box.text_frame
    example_frame.word_wrap = True
    
    example_text = """Customer Profile:
  • Name: Ravi Kumar
  • Credit Score: 780
  • Pre-approved Limit: ₹4,00,000
  • Requested: ₹4,00,000 for 36 months

Journey:
  1. Customer provides CUST101
  2. SalesAgent offers ₹4,00,000 at 10.5% interest
  3. VerificationAgent confirms KYC: ✓ Verified
  4. UnderwritingAgent: Instant approval (within limit)
  5. SanctionLetterAgent generates PDF
  6. Approval ID: TATA-PL-2025-00321

Result: ✅ Loan Approved - Sanction Letter Generated"""
    
    example_frame.text = example_text
    for para in example_frame.paragraphs:
        para.font.size = Pt(14)
        para.font.color.rgb = dark_gray
        para.space_after = Pt(6)
    
    # Save presentation
    filename = f"Tata_Capital_BFSI_Agentic_AI_{datetime.now().strftime('%Y%m%d')}.pptx"
    prs.save(filename)
    print(f"✅ Presentation created: {filename}")
    print(f"   Location: {filename}")
    return filename

if __name__ == '__main__':
    print("=" * 60)
    print("Generating 5-slide PPT for Tata Capital BFSI Agentic AI")
    print("=" * 60)
    create_presentation()
    print("=" * 60)
    print("✅ PPT generation complete!")

