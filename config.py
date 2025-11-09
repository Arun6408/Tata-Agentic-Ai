"""
Configuration file for Tata Capital BFSI Agentic AI System
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
# This must be called before accessing any environment variables
load_dotenv(override=True)

# Gemini API Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

# Gemini 2.5 Model Options (Prioritizing faster models)
# Available models (ordered by speed/faster first):
# - "gemini-2.0-flash-lite-exp" or "gemini-2.0-flash-lite" for Gemini 2.5 Flash Lite (FASTEST)
# - "gemini-2.0-flash-exp" or "gemini-2.0-flash" for Gemini 2.5 Flash Preview
# - "gemini-2.0-flash" for Gemini 2.0 Flash
# - "gemini-1.5-flash" for Gemini 1.5 Flash (fallback)

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash-lite-exp").strip()  # Default: Gemini 2.5 Flash Lite (fastest)


# Server Configuration
OFFER_MART_SERVER_URL = "http://localhost:5001"
CRM_SERVER_URL = "http://localhost:5002"
CREDIT_BUREAU_API_URL = "http://localhost:5003"

# Synthetic Customer Data
SYNTHETIC_CUSTOMERS = {
    "CUST101": {
        "id": "CUST101",
        "name": "Ravi Kumar",
        "age": 32,
        "city": "Bangalore",
        "credit_score": 780,
        "pre_approved_limit": 400000,
        "existing_loan": "Car Loan",
        "salary": 85000
    },
    "CUST102": {
        "id": "CUST102",
        "name": "Neha Sharma",
        "age": 29,
        "city": "Mumbai",
        "credit_score": 720,
        "pre_approved_limit": 500000,
        "existing_loan": "None",
        "salary": 95000
    },
    "CUST103": {
        "id": "CUST103",
        "name": "Amit Verma",
        "age": 40,
        "city": "Delhi",
        "credit_score": 650,
        "pre_approved_limit": 300000,
        "existing_loan": "Home Loan",
        "salary": 60000
    }
}

# Loan Configuration
MIN_CREDIT_SCORE = 700
MAX_EMI_TO_SALARY_RATIO = 0.5
MAX_LOAN_MULTIPLIER = 2.0

