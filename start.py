"""
Quick start script for Tata Capital BFSI Agentic AI System
Starts all mock servers and the main Flask application
"""
import subprocess
import sys
import time
import os

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import flask
        import google.generativeai
        import reportlab
        import pptx
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e.name}")
        print("Please install dependencies: pip install -r requirements.txt")
        return False

def check_env():
    """Check if .env file exists and has GEMINI_API_KEY"""
    if not os.path.exists('.env'):
        print("⚠️  Warning: .env file not found")
        print("Please create a .env file with your GEMINI_API_KEY")
        print("Example: GEMINI_API_KEY=your_key_here")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    if not os.getenv('GEMINI_API_KEY'):
        print("⚠️  Warning: GEMINI_API_KEY not set in .env file")
        return False
    
    return True

def main():
    """Main entry point"""
    print("=" * 60)
    print("Tata Capital BFSI Agentic AI - Personal Loan Sales Chatbot")
    print("=" * 60)
    print()
    
    # Check dependencies
    print("Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    print("✓ All dependencies installed")
    print()
    
    # Check environment
    print("Checking environment...")
    env_ok = check_env()
    if not env_ok:
        print("⚠️  Continuing anyway, but Gemini features may not work")
    else:
        print("✓ Environment configured")
    print()
    
    # Start the application
    print("Starting application...")
    print("=" * 60)
    print()
    
    try:
        # Import and run the app
        from app import app
        from mock_servers import start_mock_servers
        
        # Start mock servers
        start_mock_servers()
        time.sleep(2)
        
        # Start Flask app
        print("✓ Flask application starting...")
        print("Access the chatbot at: http://localhost:5000")
        print("=" * 60)
        print()
        
        # Debug: Print all registered routes
        print("\nRegistered routes:")
        for rule in app.url_map.iter_rules():
            print(f"  {rule.rule} -> {rule.endpoint} [{', '.join(rule.methods)}]")
        print()
        
        app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)
        
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()