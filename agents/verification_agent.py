"""
VerificationAgent - Performs KYC verification from dummy CRM server
"""
import requests
import config
from typing import Dict, Any

class VerificationAgent:
    """Agent responsible for KYC verification"""
    
    def __init__(self):
        self.server_url = config.CRM_SERVER_URL
    
    def verify_kyc(self, customer_id: str) -> Dict[str, Any]:
        """
        Performs KYC verification for customer
        
        Args:
            customer_id: Customer identifier
        
        Returns:
            Dictionary with verified customer details
        """
        try:
            response = requests.get(
                f"{self.server_url}/api/verify/{customer_id}",
                timeout=5
            )
            
            if response.status_code == 200:
                verified_data = response.json()
                return {
                    "status": "verified",
                    "customer_id": verified_data.get("customer_id"),
                    "name": verified_data.get("name"),
                    "phone_verified": verified_data.get("phone_verified", False),
                    "address_verified": verified_data.get("address_verified", False),
                    "kyc_status": verified_data.get("kyc_status"),
                    "age": verified_data.get("age"),
                    "city": verified_data.get("city")
                }
            else:
                return {
                    "status": "error",
                    "message": "Customer verification failed",
                    "kyc_status": "Not Found"
                }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error connecting to CRM server: {str(e)}",
                "kyc_status": "Error"
            }
    
    def is_verified(self, verification_result: Dict[str, Any]) -> bool:
        """Checks if customer is fully verified"""
        return (verification_result.get("status") == "verified" and
                verification_result.get("phone_verified") and
                verification_result.get("address_verified") and
                verification_result.get("kyc_status") == "Verified")

