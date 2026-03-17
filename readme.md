# InsureAI Assistant — Insurance Policy RAG Agent

An AI-powered chatbot that answers health insurance policy questions 
instantly using Retrieval-Augmented Generation (RAG).

## Tech Stack
Python | LangChain | ChromaDB | Groq LLaMA | Streamlit

## How to Run Locally

### 1. Clone the repo
git clone https://github.com/KrithikaBegur/insurance-rag-agent.git

### 2. Install dependencies
pip install -r requirements.txt

### 3. Get a FREE Groq API key
https://console.groq.com

### 4. Add your API key
Create a file `.streamlit/secrets.toml` and add:
GROQ_API_KEY = "your-groq-key-here"

### 5. Run the app
streamlit run app.py