"""
Mock Servers for Tata Capital BFSI Agentic AI System
Simulates OfferMartServer, CRMServer, and CreditBureauAPI
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
import config

app_offermart = Flask(__name__)
app_crm = Flask(__name__)
app_credit = Flask(__name__)
CORS(app_offermart)
CORS(app_crm)
CORS(app_credit)

# OfferMart Server - Mock API for pre-approved loan offers
@app_offermart.route('/api/offers', methods=['POST'])
def get_offers():
    """Returns loan offers based on customer profile"""
    data = request.json
    customer_id = data.get('customer_id')
    requested_amount = data.get('requested_amount', 0)
    tenure_months = data.get('tenure_months', 36)
    
    # Get customer data
    customer = config.SYNTHETIC_CUSTOMERS.get(customer_id, {})
    pre_approved_limit = customer.get('pre_approved_limit', 300000)
    credit_score = customer.get('credit_score', 700)
    
    # Calculate interest rate based on credit score
    if credit_score >= 750:
        base_rate = 10.5
    elif credit_score >= 700:
        base_rate = 11.5
    else:
        base_rate = 13.5
    
    # Negotiate amount (cap at pre-approved limit or slightly above)
    if requested_amount <= pre_approved_limit:
        offered_amount = requested_amount
    elif requested_amount <= pre_approved_limit * 1.2:
        offered_amount = int(pre_approved_limit * 1.1)
    else:
        offered_amount = int(pre_approved_limit * 1.2)
    
    return jsonify({
        "offered_interest_rate": base_rate,
        "negotiated_amount": offered_amount,
        "tenure_months": tenure_months,
        "pre_approved_limit": pre_approved_limit,
        "message": f"We can offer ₹{offered_amount:,} for {tenure_months} months at {base_rate}% interest."
    })

# CRM Server - Dummy KYC database
@app_crm.route('/api/verify/<customer_id>', methods=['GET'])
def verify_kyc(customer_id):
    """Performs KYC verification from dummy CRM server"""
    customer = config.SYNTHETIC_CUSTOMERS.get(customer_id)
    
    if not customer:
        return jsonify({
            "error": "Customer not found",
            "kyc_status": "Not Found"
        }), 404
    
    return jsonify({
        "customer_id": customer_id,
        "name": customer.get("name"),
        "phone_verified": True,
        "address_verified": True,
        "kyc_status": "Verified",
        "age": customer.get("age"),
        "city": customer.get("city")
    })

# Credit Bureau API - Mock API returning credit scores
@app_credit.route('/api/credit-check/<customer_id>', methods=['GET'])
def credit_check(customer_id):
    """Assesses loan eligibility using mock credit bureau API"""
    customer = config.SYNTHETIC_CUSTOMERS.get(customer_id)
    
    if not customer:
        return jsonify({
            "error": "Customer not found",
            "credit_score": 0
        }), 404
    
    return jsonify({
        "customer_id": customer_id,
        "credit_score": customer.get("credit_score"),
        "pre_approved_limit": customer.get("pre_approved_limit"),
        "existing_loan": customer.get("existing_loan"),
        "salary": customer.get("salary")
    })

def start_mock_servers():
    """Start all mock servers in separate threads"""
    import threading
    
    def run_offermart():
        app_offermart.run(port=5001, debug=False, use_reloader=False)
    
    def run_crm():
        app_crm.run(port=5002, debug=False, use_reloader=False)
    
    def run_credit():
        app_credit.run(port=5003, debug=False, use_reloader=False)
    
    t1 = threading.Thread(target=run_offermart, daemon=True)
    t2 = threading.Thread(target=run_crm, daemon=True)
    t3 = threading.Thread(target=run_credit, daemon=True)
    
    t1.start()
    t2.start()
    t3.start()
    
    print("✓ Mock servers started:")
    print("  - OfferMart Server: http://localhost:5001")
    print("  - CRM Server: http://localhost:5002")
    print("  - Credit Bureau API: http://localhost:5003")

if __name__ == '__main__':
    print("Starting Mock Servers...")
    print("OfferMart Server: http://localhost:5001")
    print("CRM Server: http://localhost:5002")
    print("Credit Bureau API: http://localhost:5003")
    
    start_mock_servers()
    
    # Keep main thread alive
    import time
    while True:
        time.sleep(1)

