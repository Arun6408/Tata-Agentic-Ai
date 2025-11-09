"""
Main Flask Application for Tata Capital BFSI Agentic AI Chatbot
"""
# Load environment variables FIRST before importing anything that uses them
from dotenv import load_dotenv
load_dotenv(override=True)

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from agents.master_agent import MasterAgent
import threading
import time
import os

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')

app = Flask(__name__, template_folder=TEMPLATE_DIR)
CORS(app)

# Global error handler to ensure JSON responses for API routes
@app.errorhandler(404)
def handle_404(e):
    """Handle 404 errors"""
    if hasattr(request, 'path') and request.path.startswith('/api/'):
        return jsonify({'error': 'API endpoint not found', 'path': request.path}), 404
    return e

@app.errorhandler(500)
def handle_500(e):
    """Handle 500 errors"""
    if hasattr(request, 'path') and request.path.startswith('/api/'):
        import traceback
        error_details = traceback.format_exc()
        print(f"Unhandled exception in API: {error_details}")
        return jsonify({
            'error': str(e),
            'type': type(e).__name__
        }), 500
    return e

# Initialize MasterAgent
# Note: config.py already loads dotenv, so we just import it
try:
    # Ensure dotenv is loaded (config.py should have already done this, but just to be safe)
    from dotenv import load_dotenv
    load_dotenv(override=True)
    
    # Import config after ensuring dotenv is loaded
    import config
    
    # Verify API key is loaded
    if not config.GEMINI_API_KEY:
        print("⚠️  Warning: GEMINI_API_KEY is empty")
    
    master_agent = MasterAgent()
    print("✓ MasterAgent initialized successfully")
except Exception as e:
    import traceback
    error_details = traceback.format_exc()
    print(f"⚠️  Warning: Error initializing MasterAgent: {e}")
    print(f"Traceback: {error_details}")
    print("⚠️  Make sure GEMINI_API_KEY is set in .env file")
    master_agent = None

@app.route('/')
def index():
    """Render the main chatbot interface"""
    try:
        template_path = os.path.join(TEMPLATE_DIR, 'index.html')
        if not os.path.exists(template_path):
            return f"Template not found at: {template_path}", 404
        return render_template('index.html')
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        return f"Error loading template: {str(e)}\n\nDetails:\n{error_details}", 500

@app.route('/test')
def test():
    """Test route to verify Flask is working"""
    # List all registered routes
    routes = []
    for rule in app.url_map.iter_rules():
        routes.append({
            'endpoint': rule.endpoint,
            'methods': list(rule.methods),
            'path': str(rule)
        })
    
    return jsonify({
        'status': 'ok',
        'template_dir': TEMPLATE_DIR,
        'template_exists': os.path.exists(os.path.join(TEMPLATE_DIR, 'index.html')),
        'master_agent_initialized': master_agent is not None,
        'registered_routes': routes
    })

@app.route('/api/chat', methods=['POST', 'GET', 'OPTIONS'])
def chat():
    """Handle chat messages from the frontend"""
    # Handle OPTIONS for CORS preflight
    if request.method == 'OPTIONS':
        return jsonify({'status': 'ok'}), 200
    
    # Handle GET requests (for testing)
    if request.method == 'GET':
        return jsonify({
            'status': 'ok',
            'message': 'Chat endpoint is working. Use POST to send messages.',
            'endpoint': '/api/chat'
        })
    
    try:
        # Check if request has JSON
        if not request.is_json:
            return jsonify({
                'error': 'Request must be JSON'
            }), 400
        
        data = request.get_json()
        if not data:
            return jsonify({
                'error': 'Invalid JSON in request'
            }), 400
        
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({
                'error': 'Message is required'
            }), 400
        
        # Process message through MasterAgent
        if master_agent is None:
            return jsonify({
                'error': 'MasterAgent not initialized. Please check GEMINI_API_KEY in .env file'
            }), 500
        
        try:
            response = master_agent.process_message(user_message)
        except Exception as agent_error:
            import traceback
            error_details = traceback.format_exc()
            print(f"Error in MasterAgent.process_message: {error_details}")
            return jsonify({
                'error': f'Error processing message: {str(agent_error)}',
                'type': type(agent_error).__name__
            }), 500
        
        return jsonify({
            'response': response,
            'step': master_agent.conversation_state.get('step', 0)
        })
    
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"Error in chat endpoint: {error_details}")
        return jsonify({
            'error': f'Error processing message: {str(e)}',
            'type': type(e).__name__
        }), 500

@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset the conversation"""
    try:
        if master_agent is None:
            return jsonify({
                'error': 'MasterAgent not initialized'
            }), 500
        
        master_agent.reset_conversation()
        return jsonify({
            'message': 'Conversation reset successfully'
        })
    except Exception as e:
        return jsonify({
            'error': f'Error resetting conversation: {str(e)}'
        }), 500

@app.route('/api/status', methods=['GET'])
def status():
    """Get current conversation status"""
    if master_agent is None:
        return jsonify({
            'error': 'MasterAgent not initialized'
        }), 500
    
    return jsonify({
        'step': master_agent.conversation_state.get('step', 0),
        'customer_id': master_agent.conversation_state.get('customer_id'),
        'customer_name': master_agent.conversation_state.get('customer_name'),
        'loan_amount': master_agent.conversation_state.get('loan_amount'),
        'tenure_months': master_agent.conversation_state.get('tenure_months')
    })

if __name__ == '__main__':
    print("=" * 60)
    print("Tata Capital BFSI Agentic AI - Personal Loan Sales Chatbot")
    print("=" * 60)
    print("\nStarting servers...")
    print("1. Mock Servers (OfferMart, CRM, Credit Bureau)")
    print("2. Flask Application")
    print("\nAccess the chatbot at: http://localhost:5000")
    print("=" * 60)
    
    # Debug: Print all registered routes
    print("\nRegistered routes:")
    for rule in app.url_map.iter_rules():
        print(f"  {rule.rule} -> {rule.endpoint} [{', '.join(rule.methods)}]")
    print()
    
    # Start mock servers in background
    from mock_servers import start_mock_servers
    start_mock_servers()
    
    # Give servers time to start
    time.sleep(2)
    
    # Start Flask app
    app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)

