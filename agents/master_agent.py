"""
MasterAgent - Primary orchestrator and conversational AI
Coordinates all worker agents and manages the conversation flow
Uses Google Gemini 2.5 Flash API
"""
# Ensure dotenv is loaded before importing config
from dotenv import load_dotenv
load_dotenv(override=True)

import google.generativeai as genai
from typing import Dict, Any, List
import config
from agents import SalesAgent, VerificationAgent, UnderwritingAgent, SanctionLetterAgent

class MasterAgent:
    """Primary orchestrator agent that manages the entire loan sales process"""
    
    def __init__(self):
        # Check if API key is configured
        api_key = config.GEMINI_API_KEY.strip() if config.GEMINI_API_KEY else ""
        
        if not api_key:
            raise ValueError("GEMINI_API_KEY is not set in .env file. Please add GEMINI_API_KEY=your_key to your .env file.")
        
        # Validate API key format (should start with gen- or AIza)
        if not (api_key.startswith("AIza")):
            print(f"⚠️  Warning: API key format might be incorrect. Expected to start with 'AIza', got: {api_key[:5]}...")
        
        # Configure Gemini API
        try:
            genai.configure(api_key=api_key)
            
            # Try to initialize the model
            try:
                self.model = genai.GenerativeModel(config.GEMINI_MODEL)
                print(f"✓ Gemini API initialized with model: {config.GEMINI_MODEL}")
            except Exception as model_error:
                error_msg = str(model_error)
                # If model not found or rate limited, try fallback models (prioritizing faster models)
                if "404" in error_msg or "not found" in error_msg.lower() or "429" in error_msg or "resource exhausted" in error_msg.lower():
                    if "429" in error_msg or "resource exhausted" in error_msg.lower():
                        print(f"⚠️  Rate limit hit for {config.GEMINI_MODEL}, trying faster fallback models...")
                    else:
                        print(f"⚠️  Model {config.GEMINI_MODEL} not found, trying fallback models...")
                    
                    # Prioritize faster models first
                    fallback_models = [
                        "gemini-2.0-flash-lite-exp",  # Fastest
                        "gemini-2.0-flash-lite",
                        "gemini-2.0-flash-exp",       # Flash Preview
                        "gemini-2.0-flash",            # 2.0 Flash
                        "gemini-1.5-flash"             # Fallback
                    ]
                    
                    model_initialized = False
                    for fallback_model in fallback_models:
                        if fallback_model == config.GEMINI_MODEL:
                            continue  # Skip the one that already failed
                        try:
                            self.model = genai.GenerativeModel(fallback_model)
                            print(f"✓ Using fallback model: {fallback_model}")
                            model_initialized = True
                            break
                        except:
                            continue
                    
                    if not model_initialized:
                        raise ValueError(f"Model {config.GEMINI_MODEL} not found and no fallback models worked. Error: {error_msg}")
                else:
                    raise ValueError(f"Failed to initialize model {config.GEMINI_MODEL}: {error_msg}")
                    
        except Exception as e:
            error_msg = str(e)
            if "API_KEY" in error_msg or "api key" in error_msg.lower() or "invalid" in error_msg.lower():
                raise ValueError(f"Invalid GEMINI_API_KEY: {error_msg}. Please check your .env file.")
            else:
                raise ValueError(f"Failed to initialize Gemini API: {error_msg}. Please check your GEMINI_API_KEY.")
        
        # Initialize worker agents
        self.sales_agent = SalesAgent()
        self.verification_agent = VerificationAgent()
        self.underwriting_agent = UnderwritingAgent()
        self.sanction_letter_agent = SanctionLetterAgent()
        
        # Conversation history (for context)
        self.conversation_history = []
        
        # Conversation state
        self.conversation_state = {
            "step": 0,
            "customer_id": None,
            "customer_name": None,
            "loan_amount": None,
            "tenure_months": None,
            "loan_purpose": None,
            "loan_offer": None,
            "verification_result": None,
            "eligibility_result": None,
            "sanction_letter": None
        }
        
        # System prompt
        self.system_prompt = """You are a friendly and professional loan sales representative for Tata Capital Financial Services. 
Your role is to:
1. Greet customers warmly and identify them
2. Understand their loan requirements (amount, tenure, purpose)
3. Negotiate loan terms professionally
4. Guide them through the approval process
5. Provide clear information about loan status
6. Keep your answers short and concise.

Be conversational, helpful, and maintain a professional yet friendly tone. Always be transparent about loan terms and conditions."""
    
    def _get_chat_response(self, user_message: str, additional_context: str = "") -> str:
        """Get response from Gemini model with conversation history"""
        # Build conversation context
        context = self.system_prompt
        if additional_context:
            context += "\n\n" + additional_context
        
        try:
            # Build prompt with conversation history
            prompt_parts = [context]
            
            # Add conversation history (last 10 exchanges for context)
            if self.conversation_history:
                prompt_parts.append("\n\nPrevious conversation:")
                for entry in self.conversation_history[-10:]:
                    role = "Customer" if entry["role"] == "user" else "Assistant"
                    prompt_parts.append(f"\n{role}: {entry['content']}")
            
            # Add current user message
            prompt_parts.append(f"\n\nCustomer: {user_message}")
            prompt_parts.append("\nAssistant:")
            
            # Generate response
            full_prompt = "".join(prompt_parts)
            
            
            # Generate content with proper error handling and retry logic for rate limits
            import time
            max_retries = 2
            retry_delay = 1  # seconds
            
            for attempt in range(max_retries + 1):
                try:
                    response = self.model.generate_content(
                        full_prompt,
                        generation_config={
                            "temperature": 0.7,
                            "top_p": 0.95,
                            "top_k": 40,
                            "max_output_tokens": 1024,
                        }
                    )
                    break  # Success, exit retry loop
                    
                except Exception as api_error:
                    error_msg = str(api_error)
                    
                    # Handle rate limiting (429) - retry with delay or try faster models
                    if ("429" in error_msg or "resource exhausted" in error_msg.lower()) and attempt < max_retries:
                        print(f"⚠️  Rate limit hit (attempt {attempt + 1}/{max_retries + 1}), waiting {retry_delay}s before retry...")
                        time.sleep(retry_delay)
                        retry_delay *= 2  # Exponential backoff
                        continue
                    elif "429" in error_msg or "resource exhausted" in error_msg.lower():
                        # Try switching to faster models if rate limited
                        print("⚠️  Rate limit exceeded, trying faster fallback models...")
                        fallback_models = [
                            "gemini-2.0-flash-lite-exp",
                            "gemini-2.0-flash-lite",
                            "gemini-2.0-flash-exp",
                            "gemini-2.0-flash"
                        ]
                        
                        for fallback_model in fallback_models:
                            if fallback_model == config.GEMINI_MODEL:
                                continue
                            try:
                                print(f"  Trying {fallback_model}...")
                                temp_model = genai.GenerativeModel(fallback_model)
                                response = temp_model.generate_content(
                                    full_prompt,
                                    generation_config={
                                        "temperature": 0.7,
                                        "top_p": 0.95,
                                        "top_k": 40,
                                        "max_output_tokens": 1024,
                                    }
                                )
                                print(f"✓ Successfully used {fallback_model}")
                                break
                            except:
                                continue
                        else:
                            raise ValueError(
                                f"Rate limit exceeded (429). All models are rate limited. "
                                f"Please try again in a few moments, or switch to a faster model in .env: "
                                f"GEMINI_MODEL=gemini-2.0-flash-lite-exp (fastest)"
                            )
                        break
                    
            
            # Handle response - check for blocked content or errors
            if hasattr(response, 'prompt_feedback') and response.prompt_feedback:
                if hasattr(response.prompt_feedback, 'block_reason') and response.prompt_feedback.block_reason:
                    return f"I apologize, but I couldn't process that request. Please try rephrasing your message."
            
            # Check if response has text - try multiple ways to access it
            response_text = None
            
            # Method 1: Direct text attribute
            if hasattr(response, 'text') and response.text:
                response_text = response.text
            # Method 2: From candidates
            elif hasattr(response, 'candidates') and response.candidates and len(response.candidates) > 0:
                candidate = response.candidates[0]
                if hasattr(candidate, 'content') and candidate.content:
                    if hasattr(candidate.content, 'parts') and candidate.content.parts:
                        if len(candidate.content.parts) > 0:
                            if hasattr(candidate.content.parts[0], 'text'):
                                response_text = candidate.content.parts[0].text
            
            if response_text:
                return response_text
            else:
                # Log the response structure for debugging
                print(f"Unexpected response structure: {type(response)}")
                print(f"Response attributes: {dir(response)}")
                if hasattr(response, 'candidates'):
                    print(f"Candidates: {response.candidates}")
                raise Exception("Could not extract text from Gemini API response")
            
        except ValueError as e:
            # API key or configuration error - re-raise to be handled by caller
            raise e
        except Exception as e:
            import traceback
            error_msg = str(e)
            error_type = type(e).__name__
            print(f"Gemini API Error ({error_type}): {error_msg}")
            print(f"Traceback: {traceback.format_exc()}")
            # Re-raise to be handled by caller
            raise Exception(f"Gemini API error: {error_msg}")
    
    def greet_and_identify(self, user_message: str) -> str:
        """Step 1: Greet and identify the customer"""
        response_text = self._get_chat_response(
            user_message,
            "Greet the customer warmly and ask for their customer ID (e.g., CUST101, CUST102, CUST103)."
        )
        
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": response_text})
        
        # Try to extract customer ID from message (simple pattern matching)
        if "CUST" in user_message.upper():
            import re
            match = re.search(r'CUST\d+', user_message.upper())
            if match:
                self.conversation_state["customer_id"] = match.group()
        
        self.conversation_state["step"] = 1
        return response_text
    
    def collect_loan_requirements(self, user_message: str) -> str:
        """Step 2: Collect loan requirements from customer"""
        response_text = self._get_chat_response(
            user_message,
            "Ask the customer about:\n- Loan amount needed (in rupees or lakhs)\n- Tenure (in months or years)\n- Purpose of the loan (optional)"
        )
        
        # Add to conversation history
        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": response_text})
        
        # Try to extract loan details
        import re
        amount_match = re.search(r'₹?\s*(\d+[\d,]*)\s*(?:lakh|lac|L|thousand|k)?', user_message, re.IGNORECASE)
        tenure_match = re.search(r'(\d+)\s*(?:months?|years?|yr|mon)', user_message, re.IGNORECASE)
        
        if amount_match:
            amount_str = amount_match.group(1).replace(',', '')
            if 'lakh' in user_message.lower() or 'lac' in user_message.lower() or 'L' in user_message:
                self.conversation_state["loan_amount"] = int(amount_str) * 100000
            else:
                self.conversation_state["loan_amount"] = int(amount_str)
        
        if tenure_match:
            tenure = int(tenure_match.group(1))
            if 'year' in user_message.lower() or 'yr' in user_message.lower():
                self.conversation_state["tenure_months"] = tenure * 12
            else:
                self.conversation_state["tenure_months"] = tenure
        
        self.conversation_state["step"] = 2
        return response_text
    
    def negotiate_with_sales_agent(self) -> str:
        """Step 3: Negotiate loan terms with SalesAgent"""
        if not self.conversation_state.get("customer_id"):
            return "I need your customer ID to proceed. Please provide your customer ID (e.g., CUST101)."
        
        if not self.conversation_state.get("loan_amount") or not self.conversation_state.get("tenure_months"):
            return "I need your loan amount and tenure to proceed. Please provide these details."
        
        # Call SalesAgent
        offer = self.sales_agent.negotiate_offer(
            customer_id=self.conversation_state["customer_id"],
            requested_amount=self.conversation_state["loan_amount"],
            tenure_months=self.conversation_state["tenure_months"],
            purpose=self.conversation_state.get("loan_purpose")
        )
        
        self.conversation_state["loan_offer"] = offer
        
        if offer.get("status") == "success":
            message = f"Great news! {offer.get('message')}\n\n"
            message += f"Loan Amount: ₹{offer.get('negotiated_amount'):,}\n"
            message += f"Tenure: {self.conversation_state['tenure_months']} months\n"
            message += f"Interest Rate: {offer.get('offered_interest_rate')}% per annum\n\n"
            message += "Would you like to proceed with this offer?"
            
            self.conversation_history.append({"role": "assistant", "content": message})
            self.conversation_state["step"] = 3
            return message
        else:
            return "I apologize, but I'm unable to fetch loan offers at this time. Please try again later."
    
    def verify_kyc(self) -> str:
        """Step 4: Verify KYC with VerificationAgent"""
        if not self.conversation_state.get("customer_id"):
            return "I need your customer ID to verify your details."
        
        verification = self.verification_agent.verify_kyc(self.conversation_state["customer_id"])
        self.conversation_state["verification_result"] = verification
        
        if self.verification_agent.is_verified(verification):
            self.conversation_state["customer_name"] = verification.get("name")
            message = f"✓ KYC Verification Successful!\n\n"
            message += f"Name: {verification.get('name')}\n"
            message += f"Phone: Verified ✓\n"
            message += f"Address: Verified ✓\n\n"
            message += "Proceeding to eligibility check..."
            
            self.conversation_history.append({"role": "assistant", "content": message})
            self.conversation_state["step"] = 4
            return message
        else:
            return f"KYC verification failed: {verification.get('message', 'Unknown error')}"
    
    def check_eligibility(self) -> str:
        """Step 5: Check eligibility with UnderwritingAgent"""
        if not self.conversation_state.get("loan_offer"):
            return "Please complete the loan offer negotiation first."
        
        offer = self.conversation_state["loan_offer"]
        eligibility = self.underwriting_agent.check_eligibility(
            customer_id=self.conversation_state["customer_id"],
            requested_amount=offer.get("negotiated_amount"),
            tenure_months=self.conversation_state["tenure_months"],
            interest_rate=offer.get("offered_interest_rate")
        )
        
        self.conversation_state["eligibility_result"] = eligibility
        
        if eligibility.get("decision") == "approved":
            message = "🎉 Congratulations! Your loan has been approved!\n\n"
            message += f"Reason: {eligibility.get('reason')}\n"
            message += f"Credit Score: {eligibility.get('credit_score')}\n"
            
            if eligibility.get("requires_salary_slip"):
                message += "\nNote: Please upload your salary slip for final processing.\n"
            
            message += "\nGenerating your sanction letter..."
            
            self.conversation_history.append({"role": "assistant", "content": message})
            self.conversation_state["step"] = 5
            return message
        else:
            message = f"I'm sorry, but your loan application has been rejected.\n\n"
            message += f"Reason: {eligibility.get('reason')}\n"
            if eligibility.get("credit_score"):
                message += f"Credit Score: {eligibility.get('credit_score')}\n"
            
            message += "\nIf you have any questions, please contact our customer service team."
            
            self.conversation_history.append({"role": "assistant", "content": message})
            self.conversation_state["step"] = 6  # Rejected
            return message
    
    def generate_sanction_letter(self) -> str:
        """Step 6: Generate sanction letter if approved"""
        if not self.conversation_state.get("eligibility_result") or \
           self.conversation_state["eligibility_result"].get("decision") != "approved":
            return "Loan must be approved before generating sanction letter."
        
        if not self.conversation_state.get("customer_name"):
            return "Customer name is required to generate sanction letter."
        
        offer = self.conversation_state["loan_offer"]
        letter_result = self.sanction_letter_agent.generate_sanction_letter(
            customer_name=self.conversation_state["customer_name"],
            loan_details={
                "loan_amount": offer.get("negotiated_amount"),
                "tenure_months": self.conversation_state["tenure_months"],
                "interest_rate": offer.get("offered_interest_rate")
            }
        )
        
        self.conversation_state["sanction_letter"] = letter_result
        
        if letter_result.get("status") == "success":
            message = "✅ Your sanction letter has been generated successfully!\n\n"
            message += f"Approval ID: {letter_result['content']['approval_id']}\n"
            message += f"File: {letter_result['sanction_letter']}\n\n"
            message += "Thank you for choosing Tata Capital! Your loan will be disbursed after completion of documentation.\n\n"
            message += "Is there anything else I can help you with?"
            
            self.conversation_history.append({"role": "assistant", "content": message})
            self.conversation_state["step"] = 7  # Completed
            return message
        else:
            return "Error generating sanction letter. Please contact customer service."
    
    def process_message(self, user_message: str) -> str:
        """Main method to process user messages and orchestrate the flow"""
        current_step = self.conversation_state.get("step", 0)
        
        # Step 0: Initial greeting
        if current_step == 0:
            response = self.greet_and_identify(user_message)
            return response
        
        # Step 1: Collect requirements
        elif current_step == 1:
            response = self.collect_loan_requirements(user_message)
            
            # If we have all requirements, move to negotiation
            if self.conversation_state.get("loan_amount") and self.conversation_state.get("tenure_months"):
                if "yes" in user_message.lower() or "proceed" in user_message.lower():
                    return self.negotiate_with_sales_agent()
            return response
        
        # Step 2: After collecting requirements, negotiate
        elif current_step == 2:
            if "yes" in user_message.lower() or "proceed" in user_message.lower() or \
               "accept" in user_message.lower():
                return self.negotiate_with_sales_agent()
            else:
                return self.collect_loan_requirements(user_message)
        
        # Step 3: After negotiation, verify KYC
        elif current_step == 3:
            if "yes" in user_message.lower() or "proceed" in user_message.lower():
                return self.verify_kyc()
            else:
                return self.collect_loan_requirements(user_message)
        
        # Step 4: After KYC, check eligibility
        elif current_step == 4:
            return self.check_eligibility()
        
        # Step 5: After approval, generate sanction letter
        elif current_step == 5:
            return self.generate_sanction_letter()
        
        # Step 6: Rejected
        elif current_step == 6:
            return "I understand this is disappointing. Please contact our customer service for more information about improving your eligibility."
        
        # Step 7: Completed
        elif current_step == 7:
            return "Thank you for using Tata Capital's loan services. Have a great day!"
        
        return "I'm not sure how to proceed. Please contact customer service for assistance."
    
    def reset_conversation(self):
        """Reset conversation state for new customer"""
        self.conversation_history = []
        self.conversation_state = {
            "step": 0,
            "customer_id": None,
            "customer_name": None,
            "loan_amount": None,
            "tenure_months": None,
            "loan_purpose": None,
            "loan_offer": None,
            "verification_result": None,
            "eligibility_result": None,
            "sanction_letter": None
        }
