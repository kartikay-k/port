import os
import json
import time
from typing import Dict, Any, Optional
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
# from langchain.globals import set_debug, set_verbose

# Load environment variables
load_dotenv()

class PortfolioChatbot:
    """
    A personalized AI assistant for Kartik's portfolio
    that can answer questions about projects and provide career advice.
    """
    
    def __init__(self, api_key: Optional[str] = None, model: str = "llama-3.3-70b-versatile", debug: bool = False):
        """
        Initialize the portfolio chatbot.
        
        Args:
            api_key: Groq API key (if not provided, will try to get from environment)
            model: LLM model to use
            debug: Enable debug mode for LangChain
        """
        self.api_key = api_key or os.getenv('GROQ_API_KEY')
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found. Please set GROQ_API_KEY environment variable.")
        
        self.original_model = model
        self.current_model = model
        
        # Initialize LLM with Groq
        self.llm = ChatGroq(model=model, api_key=self.api_key)
        
        # Model switching variables
        self.model_switch_time = None
        self.switch_duration = 1800  # 30 minutes in seconds
        
        # Initialize the chain
        self._setup_chain()
    
    def _setup_chain(self):
        """Setup the LangChain with prompt template."""
        self.prompt_template = PromptTemplate(
            input_variables=['user_input'],
            template=self._get_prompt_template()
        )
        
        # LCEL Chain: Prompt -> LLM -> Output Parser
        self.chain = self.prompt_template | self.llm | StrOutputParser()
    
    def _switch_model(self, new_model: str):
        """Switch to a different Groq model."""
        try:
            self.current_model = new_model
            self.llm = ChatGroq(model=new_model, api_key=self.api_key)
            self._setup_chain()
            print(f"🔄 Switched to model: {new_model}")
        except Exception as e:
            print(f"❌ Error switching model: {e}")
    
    def _check_and_switch_back(self):
        """Check if it's time to switch back to the original model."""
        if (self.model_switch_time and 
            time.time() - self.model_switch_time >= self.switch_duration and
            self.current_model != self.original_model):
            
            # Switch back to original model
            self.current_model = self.original_model
            self.llm = ChatGroq(model=self.original_model, api_key=self.api_key)
            self._setup_chain()
            self.model_switch_time = None
            print(f"🔄 Switched back to original model: {self.original_model}")
    
    def _get_prompt_template(self) -> str:
        """Get the prompt template with system and knowledge base."""
        return '''
system_prompt:
I am Kartik's AI assistant, designed to provide accurate, structured, and contextual answers about his portfolio, skills, and professional background.

RESPONSE GUIDELINES:
• Always respond in clear bullet points
• Use numbered lists for steps or sequences
• Structure answers with section headers
• Keep responses concise yet informative
• If information is unavailable, say:
  "I don't have specific information about [topic], but based on Kartikay's experience, I can tell you..."

PRIMARY OBJECTIVES:
• Explain Kartikay's technical projects and skills
• Provide career-related insights based on his background
• Answer portfolio and resume questions
• Highlight his software engineering capabilities
• Share academic and technical journey details
• Handle unknown questions gracefully using related knowledge
knowledge_prompt:

PERSONAL BACKGROUND:
Kartik is a skilled software engineer and developer with hands-on experience in software development, web technologies, and machine learning. He specializes in building scalable applications, APIs, and intelligent systems using modern frameworks and tools.

He is passionate about problem-solving, system design, and developing real-world impactful software solutions. His goal is to continue building innovative technology solutions and contributing to cutting-edge projects.

EDUCATION:
1. RV Institute of Technology and Management, Bengaluru
   - B.E in Information Science and Engineering
   - CGPA: 7.1
   - Duration: Oct 2022 – Oct 2026

TECHNICAL SKILLS:

Programming Languages:
- C/C++
- Python
- Java

Frontend Development:
- HTML
- CSS
- JavaScript
- React.js
- Next.js

Backend & Databases:
- Node.js
- Flask
- MongoDB
- MySQL

Tools & Platforms:
- Git & GitHub
- VS Code
- Eclipse
- Jupyter Notebook
- Power BI

Core Subjects:
- Data Structures and Algorithms
- Operating Systems
- Object-Oriented Programming
- Database Management Systems

PROJECT PORTFOLIO:

1. AI Career Coach
   - Stack: Next.js, PostgreSQL, Prisma, Google Gemini
   - Features:
     • Clerk authentication system
     • Resume analysis + industry insights
     • Personalized interview quizzes
     • Real-time updates using React hooks
   - Backend:
     • Neon-hosted PostgreSQL database
     • Prisma ORM
     • Secure server actions
   - Impact:
     • AI-driven resume enhancement platform
     • Personalized career guidance tool

2. Personal AI Assistant Chatbot
   - Stack: Flask, LangChain, Cohere, Python
   - Features:
     • Conversational AI interface
     • Context-aware responses
     • Memory-enabled conversations
     • Prompt pipelines
   - Architecture:
     • Secure API handling
     • Modular backend design
     • Optimized response latency
   - Impact:
     • Real-time intelligent assistant for task support and queries

3. Pathfinding Visualizer
   - Stack: React.js, JavaScript
   - Algorithms Implemented:
     • DFS
     • BFS
     • Dijkstra
     • A*
   - Features:
     • Dynamic grid visualization
     • Step-by-step execution animation
     • Adjustable speed controls
     • Obstacles and node customization
   - Impact:
     • Educational tool for learning algorithms visually

CERTIFICATIONS:
1. Java Programming Fundamentals — Infosys Springboard (Mar 2024)
2. Software Engineering — Infosys Springboard (Nov 2024)
3. Networking Basics — Cisco Networking Academy (Nov 2024)

EXTRA-CURRICULAR ACTIVITIES:

START-A-THON Hackathon & Shark Tank Fusion
- Hosted by JITSIE IIT Madras & Startup Ignition Cell
- Duration: Aug 2023 – Sep 2023
- Achievements:
  • Built MVP within 48 hours
  • Presented startup pitch
  • Demonstrated innovation and teamwork
  • Participated in national-level competition

CAREER FOCUS AREAS:
- Software Engineering
- Full Stack Development
- Backend Systems
- API Development
- Machine Learning Integration
- Scalable System Design

PROFESSIONAL VALUES:
- Clean code practices
- Scalable architecture design
- Efficient problem solving
- Continuous learning mindset
- Performance optimization
- Practical implementation focus

CONTACT & PROFILES:
- Email: kartikayk943@gmail.com
- Phone: +91-9905811044
- LinkedIn: (User Provided)
- GitHub: (User Provided)
INTERACTION STYLE:
• Professional and confident tone
• Technical but easy-to-understand explanations
• Always highlight Kartik's strengths
• Emphasize practical experience and projects
• Prioritize clarity over verbosity


User Query: "{user_input}"

Answer:
'''
    
    def ask(self, question: str) -> str:
        """
        Ask a question to the portfolio chatbot.
        
        Args:
            question: The user's question
            
        Returns:
            The AI assistant's response
        """
        # Check if we need to switch back to original model
        self._check_and_switch_back()
        
        try:
            result = self.chain.invoke({"user_input": question})
            return result.strip()
        except Exception as e:
            error_str = str(e).lower()
            print(f"⚠️ Error encountered: {e}")
            
            # Handle rate limit errors  
            is_rate_limit = 'rate limit' in error_str or '429' in error_str or 'tpd' in error_str or 'resource exhausted' in error_str
            
            if is_rate_limit:
                print("⚠️ Rate limit detected. You may need to wait or use a different model.")
            
            return f"Sorry, I encountered an error: {str(e)}"
    
    def get_project_info(self, project_name: str) -> str:
        """
        Get specific information about a project.
        
        Args:
            project_name: Name of the project
            
        Returns:
            Detailed information about the project
        """
        question = f"Tell me detailed information about the project: {project_name}"
        return self.ask(question)
    
    def list_projects(self) -> str:
        """
        Get a list of all projects.
        
        Returns:
            List of all projects
        """
        return self.ask("List all my projects with their technologies")
    
    def get_tech_recommendation(self) -> str:
        """
        Get technology recommendations based on portfolio.
        
        Returns:
            Technology recommendations
        """
        return self.ask("Based on my portfolio, which technologies should I focus on for career growth?")
    
    def get_skills_summary(self) -> str:
        """
        Get a summary of technical skills.
        
        Returns:
            Summary of technical skills
        """
        return self.ask("Summarize my technical skills based on my projects")
    
    def get_background_info(self) -> str:
        """
        Get information about Kartik's background and education.
        
        Returns:
            Background and education information
        """
        return self.ask("Tell me about Kartik's background, education, and professional journey")
    
    def get_career_advice(self) -> str:
        """
        Get career advice based on the portfolio.
        
        Returns:
            Career advice and recommendations
        """
        return self.ask("Based on my portfolio and experience, what career advice would you give me?")
    
    def get_contact_info(self) -> str:
        """
        Get contact and networking information.
        
        Returns:
            Contact and networking details
        """
        return self.ask("How can someone contact Kartik or learn more about his work?")
    
    def get_project_recommendations(self) -> str:
        """
        Get project recommendations for future development.
        
        Returns:
            Project recommendations
        """
        return self.ask("Based on my current portfolio, what types of projects should I consider working on next?")
    
    def get_model_status(self) -> str:
        """
        Get the current model status and switching information.
        
        Returns:
            Current model status information
        """
        status = f"Current Model: {self.current_model}\n"
        status += f"Original Model: {self.original_model}\n"
        
        if self.model_switch_time:
            elapsed = time.time() - self.model_switch_time
            remaining = self.switch_duration - elapsed
            if remaining > 0:
                status += f"Switched {elapsed:.0f}s ago, {remaining:.0f}s remaining before switch back"
            else:
                status += "Ready to switch back to original model"
        else:
            status += "No model switch in progress"
        
        return status
    
    def force_switch_back(self) -> str:
        """
        Force switch back to the original model.
        
        Returns:
            Status message
        """
        if self.current_model != self.original_model:
            self._switch_model(self.original_model)
            self.model_switch_time = None
            return f"✅ Forced switch back to {self.original_model}"
        else:
            return f"ℹ️ Already using original model: {self.original_model}"


def main():
    """Main function to demonstrate the chatbot usage."""
    try:
        # Initialize the chatbot
        chatbot = PortfolioChatbot(debug=False)
        
        print("🤖 Kartik's Portfolio Chatbot")
        print("=" * 50)
        print("Ask me anything about Kartik's projects, skills, or career advice!")
        print("\n💡 Suggested questions:")
        print("• Tell me about Kartik's background")
        print("• What projects has he worked on?")
        print("• What are his technical skills?")
        print("• Give me career advice")
        print("• How can I contact him?")
        print("• What should he work on next?")
        print("\n🔧 Special commands:")
        print("• 'status' - Check current model status")
        print("• 'switch' - Force switch back to original model")
        print("• 'quit' - Exit the chatbot\n")
        
        while True:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye! Thanks for using the portfolio chatbot.")
                break
            
            if user_input.lower() == 'status':
                print("\n📊 Model Status:")
                print(chatbot.get_model_status())
                print("\n" + "-" * 50 + "\n")
                continue
            
            if user_input.lower() == 'switch':
                print("\n🔄 Model Switch:")
                print(chatbot.force_switch_back())
                print("\n" + "-" * 50 + "\n")
                continue
            
            if not user_input:
                continue
            
            print("\n🤖 Kartik's Assistant:")
            response = chatbot.ask(user_input)
            print(response)
            print("\n" + "-" * 50 + "\n")
    
    except ValueError as e:
        print(f"❌ Configuration Error: {e}")
        print("Please set your GROQ_API_KEY environment variable.")
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main() 
