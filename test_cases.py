"""
Test Cases for Tata Capital BFSI Agentic AI System
Tests different customer scenarios and edge cases
"""
import config

# Test Case 1: Instant Approval (CUST101 - Ravi Kumar)
TEST_CASE_1 = {
    "customer_id": "CUST101",
    "name": "Ravi Kumar",
    "scenario": "Instant Approval",
    "description": "Customer with good credit score requesting amount within pre-approved limit",
    "loan_amount": 400000,  # Within pre-approved limit
    "tenure_months": 36,
    "expected_result": "approved",
    "expected_reason": "Instant approval - within pre-approved limit"
}

# Test Case 2: Needs Salary Verification (CUST102 - Neha Sharma)
TEST_CASE_2 = {
    "customer_id": "CUST102",
    "name": "Neha Sharma",
    "scenario": "Salary Verification Required",
    "description": "Customer requesting amount between pre-approved limit and 2x limit",
    "loan_amount": 800000,  # Between 500k and 1M (2x limit)
    "tenure_months": 48,
    "expected_result": "approved",
    "expected_reason": "Approved after salary verification",
    "requires_salary_slip": True
}

# Test Case 3: Rejection - Low Credit Score (CUST103 - Amit Verma)
TEST_CASE_3 = {
    "customer_id": "CUST103",
    "name": "Amit Verma",
    "scenario": "Rejection - Low Credit Score",
    "description": "Customer with credit score below 700",
    "loan_amount": 300000,
    "tenure_months": 36,
    "expected_result": "rejected",
    "expected_reason": "Credit score 650 is below minimum requirement of 700"
}

# Test Case 4: Rejection - Amount Too High (CUST101)
TEST_CASE_4 = {
    "customer_id": "CUST101",
    "name": "Ravi Kumar",
    "scenario": "Rejection - Amount Exceeds Limit",
    "description": "Customer requesting amount more than 2x pre-approved limit",
    "loan_amount": 900000,  # More than 2x 400k = 800k
    "tenure_months": 36,
    "expected_result": "rejected",
    "expected_reason": "Requested amount exceeds maximum eligible limit"
}

# Test Case 5: Rejection - High EMI Ratio (CUST103)
TEST_CASE_5 = {
    "customer_id": "CUST103",
    "name": "Amit Verma",
    "scenario": "Rejection - EMI Too High",
    "description": "Customer with EMI exceeding 50% of salary",
    "loan_amount": 500000,  # Would result in high EMI
    "tenure_months": 24,
    "expected_result": "rejected",
    "expected_reason": "EMI exceeds 50% of salary"
}

# All test cases
ALL_TEST_CASES = [
    TEST_CASE_1,
    TEST_CASE_2,
    TEST_CASE_3,
    TEST_CASE_4,
    TEST_CASE_5
]

def print_test_cases():
    """Print all test cases for reference"""
    print("=" * 80)
    print("TATA CAPITAL BFSI AGENTIC AI - TEST CASES")
    print("=" * 80)
    print()
    
    for i, test_case in enumerate(ALL_TEST_CASES, 1):
        print(f"Test Case {i}: {test_case['scenario']}")
        print(f"  Customer: {test_case['name']} ({test_case['customer_id']})")
        print(f"  Description: {test_case['description']}")
        print(f"  Loan Amount: ₹{test_case['loan_amount']:,}")
        print(f"  Tenure: {test_case['tenure_months']} months")
        print(f"  Expected Result: {test_case['expected_result'].upper()}")
        print(f"  Expected Reason: {test_case['expected_reason']}")
        if test_case.get('requires_salary_slip'):
            print(f"  Note: Requires salary slip verification")
        print()

if __name__ == '__main__':
    print_test_cases()

