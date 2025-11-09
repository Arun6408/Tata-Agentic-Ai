# Quick Start Guide

## 🚀 Fast Setup (3 Steps)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up Environment
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

### Step 3: Start the Application
```bash
python start.py
```

Or manually:
```bash
# Terminal 1: Start mock servers
python mock_servers.py

# Terminal 2: Start Flask app
python app.py
```

## 🌐 Access the Chatbot

Open your browser and navigate to:
```
http://localhost:5000
```

## 💬 Test with Sample Customers

Use these customer IDs to test:
- **CUST101** - Ravi Kumar (Good credit, instant approval)
- **CUST102** - Neha Sharma (Good credit, needs salary verification)
- **CUST103** - Amit Verma (Low credit score, will be rejected)

## 📊 Generate PPT

To generate the 5-slide presentation:
```bash
python generate_ppt.py
```

## 🧪 View Test Cases

To see all test scenarios:
```bash
python test_cases.py
```

## 📁 Project Structure

```
tata-agentic-ai/
├── agents/              # All agent implementations
├── templates/           # HTML UI
├── sanction_letters/    # Generated PDFs (created at runtime)
├── app.py               # Main Flask application
├── mock_servers.py      # Mock API servers
├── config.py            # Configuration
├── start.py             # Quick start script
├── test_cases.py        # Test scenarios
├── generate_ppt.py      # PPT generation
└── requirements.txt     # Dependencies
```

## ⚠️ Troubleshooting

### Issue: Gemini API Key Error
- Make sure `.env` file exists with `GEMINI_API_KEY=your_key`
- Check that the API key is valid
- Get your API key from: https://makersuite.google.com/app/apikey

### Issue: Port Already in Use
- Make sure ports 5000, 5001, 5002, 5003 are available
- Stop any other applications using these ports

### Issue: Module Not Found
- Run `pip install -r requirements.txt`
- Make sure you're in the project root directory

## 📝 Example Conversation Flow

1. User: "Hi, I'm CUST101"
2. Bot: "Welcome! What loan amount do you need?"
3. User: "I need ₹4 lakh for 36 months"
4. Bot: "Great! We can offer ₹4,00,000 at 10.5% interest. Proceed?"
5. User: "Yes"
6. Bot: "✓ KYC Verified! 🎉 Loan Approved! ✅ Sanction Letter Generated!"

---

For detailed documentation, see [README.md](README.md)

