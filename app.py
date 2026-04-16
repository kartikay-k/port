from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import os
from portfolio_chatbot import PortfolioChatbot
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Enable CORS for all routes, allowing all origins
CORS(app)

# Global chatbot instance
chatbot = None

def initialize_chatbot():
    """Initialize the portfolio chatbot"""
    global chatbot
    try:
        chatbot = PortfolioChatbot(debug=False)
        print("Portfolio Chatbot initialized successfully!")
        return True
    except Exception as e:
        print(f"Error initializing chatbot: {e}")
        chatbot = None
        return False

# Routes

@app.route('/')
def home():
    """Main web interface"""
    return render_template('index.html')

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "message": "Kartik's Portfolio Chatbot API is running",
        "chatbot_initialized": chatbot is not None
    }), 200

@app.route('/api/ask', methods=['POST'])
def api_ask():
    """Main chat endpoint"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized. Please check your API key configuration.",
                "success": False
            }), 500
        
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                "error": "Missing 'question' field in request body",
                "success": False
            }), 400
        
        question = data['question'].strip()
        
        if not question:
            return jsonify({
                "error": "Question cannot be empty",
                "success": False
            }), 400
        
        # Get response from chatbot
        response = chatbot.ask(question)
        
        return jsonify({
            "question": question,
            "response": response,
            "success": True,
            "model_status": chatbot.get_model_status() if hasattr(chatbot, 'get_model_status') else "Model info not available"
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Internal server error: {str(e)}",
            "success": False
        }), 500

@app.route('/api/projects', methods=['GET'])
def api_list_projects():
    """Get all projects"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        projects = chatbot.list_projects()
        
        return jsonify({
            "projects": projects,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching projects: {str(e)}",
            "success": False
        }), 500

@app.route('/api/projects/<project_name>', methods=['GET'])
def api_get_project(project_name):
    """Get specific project information"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        project_info = chatbot.get_project_info(project_name)
        
        return jsonify({
            "project_name": project_name,
            "project_info": project_info,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching project info: {str(e)}",
            "success": False
        }), 500

@app.route('/api/skills', methods=['GET'])
def api_get_skills():
    """Get technical skills summary"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        skills = chatbot.get_skills_summary()
        
        return jsonify({
            "skills": skills,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching skills: {str(e)}",
            "success": False
        }), 500

@app.route('/api/background', methods=['GET'])
def api_get_background():
    """Get background information"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        background = chatbot.get_background_info()
        
        return jsonify({
            "background": background,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching background: {str(e)}",
            "success": False
        }), 500

@app.route('/api/career-advice', methods=['GET'])
def api_get_career_advice():
    """Get career advice"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        advice = chatbot.get_career_advice()
        
        return jsonify({
            "career_advice": advice,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching career advice: {str(e)}",
            "success": False
        }), 500

@app.route('/api/contact', methods=['GET'])
def api_get_contact():
    """Get contact information"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        contact = chatbot.get_contact_info()
        
        return jsonify({
            "contact": contact,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching contact info: {str(e)}",
            "success": False
        }), 500

@app.route('/api/status', methods=['GET'])
def api_get_status():
    """Get model status"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        status = chatbot.get_model_status()
        
        return jsonify({
            "model_status": status,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error fetching status: {str(e)}",
            "success": False
        }), 500

@app.route('/api/switch-model', methods=['POST'])
def api_switch_model():
    """Force switch back to original model"""
    try:
        if not chatbot:
            return jsonify({
                "error": "Chatbot not initialized",
                "success": False
            }), 500
        
        result = chatbot.force_switch_back()
        
        return jsonify({
            "switch_result": result,
            "success": True
        }), 200
        
    except Exception as e:
        return jsonify({
            "error": f"Error switching model: {str(e)}",
            "success": False
        }), 500

@app.route('/api/docs', methods=['GET'])
def api_docs():
    """API documentation"""
    docs = {
        "title": "Kartik's Portfolio Chatbot API",
        "version": "1.0.0",
        "description": "RESTful API for interacting with Kartik's portfolio chatbot",
        "base_url": request.host_url + "api",
        "cors": "Enabled for all origins. Contact admin for specific origin restrictions.",
        "endpoints": {
            "health": {
                "method": "GET",
                "url": "/api/health",
                "description": "Health check endpoint"
            },
            "ask": {
                "method": "POST",
                "url": "/api/ask",
                "description": "Ask a question to the chatbot",
                "body": {
                    "question": "Your question here"
                }
            },
            "projects": {
                "method": "GET",
                "url": "/api/projects",
                "description": "Get all projects"
            },
            "specific_project": {
                "method": "GET",
                "url": "/api/projects/{project_name}",
                "description": "Get information about a specific project"
            },
            "skills": {
                "method": "GET",
                "url": "/api/skills",
                "description": "Get technical skills summary"
            },
            "background": {
                "method": "GET",
                "url": "/api/background",
                "description": "Get background information"
            },
            "career_advice": {
                "method": "GET",
                "url": "/api/career-advice",
                "description": "Get career advice"
            },
            "contact": {
                "method": "GET",
                "url": "/api/contact",
                "description": "Get contact information"
            },
            "status": {
                "method": "GET",
                "url": "/api/status",
                "description": "Get current model status"
            },
            "switch_model": {
                "method": "POST",
                "url": "/api/switch-model",
                "description": "Force switch back to original model"
            }
        },
        "example_usage": {
            "curl_ask": f"curl -X POST {request.host_url}api/ask -H \"Content-Type: application/json\" -d '{{\"question\": \"Tell me about Kartik\"}}'",
            "curl_projects": f"curl -X GET {request.host_url}api/projects",
            "curl_skills": f"curl -X GET {request.host_url}api/skills"
        }
    }
    
    return jsonify(docs), 200

def main():
    """Main function to run the Flask application"""
    try:
        # Check if API key is available
        api_key = os.getenv('GROQ_API_KEY')
        if not api_key:
            print("Warning: GROQ_API_KEY not found in environment variables")
            print("Please set your GROQ_API_KEY environment variable or create a .env file")
            print("The chatbot may not work without proper API configuration")
        
        # Initialize the chatbot
        # Initialize the chatbot
        if initialize_chatbot():
            print("Chatbot initialized")
        else:
            print("Chatbot failed to initialize (Portfolio will still work, but chat will be disabled)")
            
        print("Launching Kartik's Portfolio Chatbot...")
        print("Web Interface: http://localhost:7860")
        print("API Endpoints: http://localhost:7860/api/*")
        print("API Documentation: http://localhost:7860/api/docs")
        
        # Run the Flask app
        app.run(
            host="0.0.0.0",
            port=7860,
            debug=True,
            use_reloader=False 
        )
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Error launching the application: {e}")
        print("Please check your configuration and try again")

if __name__ == "__main__":

    main()

