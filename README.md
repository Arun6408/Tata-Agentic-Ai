# Tata Capital BFSI Agentic AI – Personal Loan Sales Chatbot

An AI-driven conversational system that simulates a human sales process to increase personal loan sales using a multi-agent architecture.

## 🎯 Objective

Increase personal loan sales by using an AI-driven conversational system that simulates a human sales process.

## 🏗️ Architecture

### Multi-Agent System

#### MasterAgent (Orchestrator)
- Primary conversational AI that engages with customers
- Coordinates all worker agents
- Manages the end-to-end conversation flow
- Responsibilities:
  - Greet and identify customers
  - Collect loan requirements (amount, tenure, purpose)
  - Trigger and coordinate worker agents
  - Summarize outcomes and end conversations

#### Worker Agents

1. **SalesAgent**
   - Negotiates loan amount, tenure, and interest rates
   - Connects to OfferMartServer for pre-approved offers
   - Generates customer interest with competitive offers

2. **VerificationAgent**
   - Performs KYC verification from CRM server
   - Validates customer identity, phone, and address
   - Returns verified customer details

3. **UnderwritingAgent**
   - Assesses loan eligibility using credit bureau API
   - Applies business rules for approval/rejection
   - Decision logic:
     - Credit score < 700 → Reject
     - Amount ≤ pre-approved limit → Instant approval
     - Amount ≤ 2× pre-approved limit → Salary verification
     - EMI must be ≤ 50% of salary
     - Amount > 2× pre-approved limit → Reject

4. **SanctionLetterAgent**
   - Generates automated PDF sanction letters
   - Includes customer name, loan details, and approval number
   - Creates professional loan approval documents

## 📊 Data Systems

- **OfferMartServer**: Mock API for pre-approved loan offers (Port 5001)
- **CRMServer**: Dummy KYC database (Port 5002)
- **CreditBureauAPI**: Mock API returning credit scores 300-900 (Port 5003)
- **FileUploadService**: Simulated salary slip upload (PDF/Image)

## 👥 Synthetic Customer Data

The system includes three test customers:

1. **CUST101 - Ravi Kumar**
   - Age: 32, City: Bangalore
   - Credit Score: 780
   - Pre-approved Limit: ₹4,00,000
   - Salary: ₹85,000

2. **CUST102 - Neha Sharma**
   - Age: 29, City: Mumbai
   - Credit Score: 720
   - Pre-approved Limit: ₹5,00,000
   - Salary: ₹95,000

3. **CUST103 - Amit Verma**
   - Age: 40, City: Delhi
   - Credit Score: 650
   - Pre-approved Limit: ₹3,00,000
   - Salary: ₹60,000

## 🚀 Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key (Gemini 2.5 Flash)

### Installation

1. **Clone or navigate to the project directory**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

4. **Start the mock servers** (in a separate terminal)
   ```bash
   python mock_servers.py
   ```
   This will start:
   - OfferMart Server on http://localhost:5001
   - CRM Server on http://localhost:5002
   - Credit Bureau API on http://localhost:5003

5. **Start the main application** (in another terminal)
   ```bash
   python app.py
   ```

6. **Access the chatbot**
   Open your browser and navigate to:
   ```
   http://localhost:5000
   ```

## 💬 Usage

### Starting a Conversation

1. Open the chatbot interface at http://localhost:5000
2. Provide your Customer ID (e.g., CUST101, CUST102, or CUST103)
3. Follow the conversation flow:
   - Provide loan amount (e.g., "₹4 lakh" or "400000")
   - Specify tenure (e.g., "36 months" or "3 years")
   - Mention loan purpose (optional)

### Example Conversation Flow

```
User: Hi, I'm CUST101
Bot: Welcome! I can help you with a personal loan. What amount do you need?

User: I need ₹4 lakh for 36 months
Bot: Great! Let me check available offers...
     [SalesAgent negotiates offer]
     We can offer ₹4,00,000 for 36 months at 10.5% interest. Proceed?

User: Yes
Bot: [VerificationAgent verifies KYC]
     ✓ KYC Verification Successful!
     [UnderwritingAgent checks eligibility]
     🎉 Congratulations! Your loan has been approved!
     [SanctionLetterAgent generates PDF]
     ✅ Your sanction letter has been generated!
```

## 🧪 Test Cases

Run test cases to see different scenarios:

```bash
python test_cases.py
```

Test cases include:
- **Test Case 1**: Instant approval (within pre-approved limit)
- **Test Case 2**: Salary verification required
- **Test Case 3**: Rejection due to low credit score
- **Test Case 4**: Rejection due to amount exceeding limit
- **Test Case 5**: Rejection due to high EMI ratio

## 📊 Generate Presentation

Generate a 5-slide PPT showing the journey:

```bash
python generate_ppt.py
```

This creates a PowerPoint presentation with:
1. Title slide
2. Architecture overview
3. Customer journey flow
4. Decision logic & edge cases
5. Example journey (Ravi Kumar)

## 📁 Project Structure

```
tata-agentic-ai/
├── agents/
│   ├── __init__.py
│   ├── master_agent.py          # Main orchestrator
│   ├── sales_agent.py            # Loan negotiation
│   ├── verification_agent.py    # KYC verification
│   ├── underwriting_agent.py    # Eligibility assessment
│   └── sanction_letter_agent.py # PDF generation
├── templates/
│   └── index.html                # Chatbot UI
├── sanction_letters/             # Generated PDFs (created at runtime)
├── app.py                        # Main Flask application
├── mock_servers.py               # Mock API servers
├── config.py                     # Configuration
├── test_cases.py                 # Test scenarios
├── generate_ppt.py               # PPT generation script
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## 🔄 End-to-End Flow

1. Customer clicks ad → lands on chatbot
2. MasterAgent greets and understands intent
3. SalesAgent negotiates offer from OfferMartServer
4. VerificationAgent validates KYC from CRMServer
5. UnderwritingAgent checks credit and eligibility from CreditBureauAPI
6. If approved → SanctionLetterAgent generates PDF
7. MasterAgent thanks user and closes chat

## 🎯 Edge Cases Handled

- **Low credit score (<700)**: Polite rejection message
- **Loan amount ≤ 2× pre-approved limit**: Salary slip upload requested
- **All good**: Instant PDF sanction letter generated
- **Amount exceeds 2× limit**: Rejection with clear reason
- **High EMI ratio**: Rejection if EMI > 50% of salary

## 🔧 Configuration

Edit `config.py` to customize:
- OpenAI model (default: gpt-4o-mini)
- Server URLs
- Credit score thresholds
- EMI to salary ratio limits
- Synthetic customer data

## 📝 Notes

- The system uses mock servers for demonstration purposes
- All customer data is synthetic
- Sanction letters are generated as PDFs in the `sanction_letters/` directory
- The chatbot interface is responsive and works on desktop and mobile

## 🤝 Support

For issues or questions, please refer to the test cases or check the agent implementations in the `agents/` directory.

## 📄 License

This project is for demonstration purposes as part of the Tata Capital BFSI Agentic AI initiative.

---

**Built with**: Python, Flask, Google Gemini 2.5 Flash, ReportLab, Python-PPTX

