# 🤖 Kartik's Portfolio Chatbot

A personalized AI assistant designed to showcase Kartik's portfolio, skills, and projects. Built with **Flask**, **LangChain**, and **Groq API**.

## ✨ Features

- **Personalized Knowledge Base**: Answers questions about Kartik's background, education, and projects.
- **Fast AI Responses**: Powered by **Groq API** with Llama 3.3 70B model for quick, accurate responses.
- **Interactive UI**: Clean, responsive web interface for chatting.
- **REST API**: Exposes endpoints for chat, project listing, and status checks.

## 🛠️ Technology Stack

- **Backend**: Python, Flask
- **AI/LLM**: LangChain, Groq API
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- API Key for **Groq**

### Installation

1.  **Clone the repository**:

    ```bash
    git clone https://github.com/CSEStudentAbhi/Flask-Ai-Assisstent.git
    cd Flask-Ai-Assisstent
    ```

2.  **Install dependencies**:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Environment Variables**:
    Create a `.env` file in the root directory:
    ```ini
    GROQ_API_KEY=your_groq_api_key_here
    ```

### Running the Application

Start the Flask server:

```bash
python app.py
```

The application will be available at:

- **Web Interface**: `http://localhost:7860`
- **API Docs**: `http://localhost:7860/api/docs`

## 📁 Project Structure

- `app.py`: Main Flask application and server configuration.
- `portfolio_chatbot.py`: Core chatbot logic, LangChain integration, and prompt engineering.
- `requirements.txt`: Python dependencies.
- `.env`: Environment variables (API keys).

## ⚠️ Notes

- **Secrets Management**: Ensure `.env` is added to `.gitignore` to prevent leaking API keys.
- **Rate Limits**: The application handles Groq rate limits automatically by switchingproviders.

## 📄 License

This project is for portfolio demonstration purposes.
