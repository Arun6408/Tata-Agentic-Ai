"""
UnderwritingAgent - Assesses loan eligibility using mock credit bureau API
"""
import requests
import config
from typing import Dict, Any

class UnderwritingAgent:
    """Agent responsible for loan underwriting and eligibility assessment"""
    
    def __init__(self):
        self.server_url = config.CREDIT_BUREAU_API_URL
        self.min_credit_score = config.MIN_CREDIT_SCORE
        self.max_emi_ratio = config.MAX_EMI_TO_SALARY_RATIO
        self.max_loan_multiplier = config.MAX_LOAN_MULTIPLIER
    
    def check_eligibility(self, customer_id: str, requested_amount: int, 
                         tenure_months: int, interest_rate: float) -> Dict[str, Any]:
        """
        Assesses loan eligibility based on credit check and rules
        
        Rules:
        1. If credit_score < 700 → Reject
        2. If requested_amount ≤ pre_approved_limit → Approve instantly
        3. If requested_amount ≤ 2 × pre_approved_limit → Ask for salary slip
        4. Approve only if EMI ≤ 50% of salary
        5. Reject if requested_amount > 2 × pre_approved_limit
        
        Args:
            customer_id: Customer identifier
            requested_amount: Requested loan amount
            tenure_months: Loan tenure in months
            interest_rate: Interest rate percentage
        
        Returns:
            Dictionary with eligibility decision and details
        """
        try:
            # Get credit check from bureau
            response = requests.get(
                f"{self.server_url}/api/credit-check/{customer_id}",
                timeout=5
            )
            
            if response.status_code != 200:
                return {
                    "status": "error",
                    "decision": "rejected",
                    "reason": "Unable to fetch credit information"
                }
            
            credit_data = response.json()
            credit_score = credit_data.get("credit_score", 0)
            pre_approved_limit = credit_data.get("pre_approved_limit", 0)
            salary = credit_data.get("salary", 0)
            
            # Rule 1: Check credit score
            if credit_score < self.min_credit_score:
                return {
                    "status": "rejected",
                    "decision": "rejected",
                    "reason": f"Credit score {credit_score} is below minimum requirement of {self.min_credit_score}",
                    "credit_score": credit_score,
                    "pre_approved_limit": pre_approved_limit
                }
            
            # Rule 5: Check if amount exceeds 2x pre-approved limit
            if requested_amount > pre_approved_limit * self.max_loan_multiplier:
                return {
                    "status": "rejected",
                    "decision": "rejected",
                    "reason": f"Requested amount ₹{requested_amount:,} exceeds maximum eligible limit of ₹{int(pre_approved_limit * self.max_loan_multiplier):,}",
                    "credit_score": credit_score,
                    "pre_approved_limit": pre_approved_limit
                }
            
            # Calculate EMI
            monthly_rate = interest_rate / 12 / 100
            emi = requested_amount * (monthly_rate * (1 + monthly_rate) ** tenure_months) / \
                  ((1 + monthly_rate) ** tenure_months - 1)
            
            # Rule 2: Instant approval if within pre-approved limit
            if requested_amount <= pre_approved_limit:
                return {
                    "status": "approved",
                    "decision": "approved",
                    "reason": "Instant approval - within pre-approved limit",
                    "credit_score": credit_score,
                    "pre_approved_limit": pre_approved_limit,
                    "emi": round(emi, 2),
                    "requires_salary_slip": False
                }
            
            # Rule 3 & 4: Check if within 2x limit and EMI ratio
            if requested_amount <= pre_approved_limit * self.max_loan_multiplier:
                emi_ratio = emi / salary if salary > 0 else 1
                
                if emi_ratio <= self.max_emi_ratio:
                    return {
                        "status": "approved",
                        "decision": "approved",
                        "reason": "Approved after salary verification",
                        "credit_score": credit_score,
                        "pre_approved_limit": pre_approved_limit,
                        "emi": round(emi, 2),
                        "emi_ratio": round(emi_ratio, 3),
                        "requires_salary_slip": True
                    }
                else:
                    return {
                        "status": "rejected",
                        "decision": "rejected",
                        "reason": f"EMI ₹{round(emi, 2):,} exceeds 50% of salary (₹{salary:,})",
                        "credit_score": credit_score,
                        "pre_approved_limit": pre_approved_limit,
                        "emi": round(emi, 2),
                        "emi_ratio": round(emi_ratio, 3)
                    }
            
            return {
                "status": "rejected",
                "decision": "rejected",
                "reason": "Unable to determine eligibility",
                "credit_score": credit_score
            }
            
        except Exception as e:
            return {
                "status": "error",
                "decision": "rejected",
                "reason": f"Error during underwriting: {str(e)}"
            }

