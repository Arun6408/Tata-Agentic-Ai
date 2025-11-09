# test_gemini_api.py

from google import genai
from dotenv import load_dotenv
import os

def test_gemini_api():
    # Load environment variables from .env file
    load_dotenv()

    # Get the API key from environment variables
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("❌ GEMINI_API_KEY not found in .env file.")
        return

    try:
        # Initialize the Gemini client
        client = genai.Client(api_key=api_key)

        # Test a simple prompt
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Hello Gemini! Please confirm that the API key works."
        )

        print("✅ API connection successful!")
        print("Gemini Response:", response.text)

    except Exception as e:
        print("❌ API test failed.")
        print("Error:", e)

if __name__ == "__main__":
    test_gemini_api()
