"""
SalesAgent - Discusses loan amount, tenure, interest rate and generates customer interest
"""
import requests
import config
from typing import Dict, Any

class SalesAgent:
    """Agent responsible for negotiating loan terms with customers"""
    
    def __init__(self):
        self.server_url = config.OFFER_MART_SERVER_URL
    
    def negotiate_offer(self, customer_id: str, requested_amount: int, 
                       tenure_months: int, purpose: str = None) -> Dict[str, Any]:
        """
        Negotiates loan offer with customer
        
        Args:
            customer_id: Customer identifier
            requested_amount: Requested loan amount
            tenure_months: Loan tenure in months
            purpose: Purpose of loan (optional)
        
        Returns:
            Dictionary with negotiated offer details
        """
        try:
            response = requests.post(
                f"{self.server_url}/api/offers",
                json={
                    "customer_id": customer_id,
                    "requested_amount": requested_amount,
                    "tenure_months": tenure_months,
                    "purpose": purpose
                },
                timeout=5
            )
            
            if response.status_code == 200:
                offer_data = response.json()
                return {
                    "status": "success",
                    "offered_interest_rate": offer_data.get("offered_interest_rate"),
                    "negotiated_amount": offer_data.get("negotiated_amount"),
                    "tenure_months": tenure_months,
                    "message": offer_data.get("message"),
                    "pre_approved_limit": offer_data.get("pre_approved_limit")
                }
            else:
                return {
                    "status": "error",
                    "message": "Unable to fetch loan offers at this time"
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error connecting to offer server: {str(e)}"
            }
    
    def format_offer_message(self, offer: Dict[str, Any]) -> str:
        """Formats the offer into a customer-friendly message"""
        if offer.get("status") == "success":
            return offer.get("message", "We have a great offer for you!")
        return offer.get("message", "We're unable to process your request at this time.")

