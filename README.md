# Chatgpt-Rag-App-mem0
# PDF Chatbot with RAG, RLHF & Memory

A secure, multi-user Streamlit web application that functions as a document-based chatbot. It leverages Retrieval-Augmented Generation (RAG) for answering questions from uploaded PDFs, integrates long-term memory to remember user preferences, and incorporates Reinforcement Learning from Human Feedback (RLHF) to improve interactions.

## Features

- **Multi-User Authentication**: Secure login and registration system for individual user sessions.
- **Retrieval-Augmented Generation (RAG)**: Upload PDF documents to provide specific context for the AI. Uses Azure OpenAI Embeddings and Chroma DB for vector storage and retrieval.
- **Long-Term Memory**: Integrates **Mem0** (`mem0ai`) to store and retrieve important facts and user preferences across multiple sessions.
- **Reinforcement Learning from Human Feedback (RLHF)**: 
  - **👍 Thumbs Up**: Saves the prompt and successful response to the database for future learning.
  - **👎 Thumbs Down**: Automatically retries and generates a fresh, alternative response from the assistant.
- **Dual LLM Engines**: Utilizes Azure OpenAI to seamlessly switch between a strict document-based assistant and a creative general-purpose AI.
- **Persistent Chat History**: Previous conversations and interactions are saved and restored upon user login.

## Tech Stack

- **Frontend / UI**: Streamlit
- **LLM & Embeddings**: Azure OpenAI
- **Orchestration**: LangChain (`langchain-core`, `langchain-community`, `langchain-chroma`)
- **Vector Database**: Chroma DB
- **Memory Management**: Mem0 (`mem0ai`)
- **Environment Management**: Python-dotenv

## Folder Structure

```text
Chatgpt-rag-app-Mem0/
├── app.py                  # Main Streamlit application entry point
├── config.py               # Configuration and Azure environment variables
├── db.py                   # Database collections setup for chat and feedback
├── requirements.txt        # Python dependencies
├── auth/                   # User authentication logic (login, register)
├── chat/                   # Chat UI, history management, and LLM engine configuration
├── feedback/               # RLHF mechanism (thumbs up/down handling)
├── memory/                 # Mem0 integration for long-term user memory
├── rag/                    # PDF loading, text splitting, and RAG pipeline using Chroma
└── utils/                  # Helper utilities (e.g., Streamlit session initialization)
```

## Setup and Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Likithkumarr/Chatgpt-Rag-App-mem0.git
   cd Chatgpt-rag-app-Mem0
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv myenv
   # On Windows:
   myenv\Scripts\activate
   # On macOS/Linux:
   source myenv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   Create a `.env` file in the root directory and add the necessary API keys and endpoints:
   ```env
   MEM0_API_KEY=your_mem0_api_key_here
   # Add your Azure OpenAI variables expected by config.py here
   ```

## Usage Instructions

1. **Run the application:**
   ```bash
   streamlit run app.py
   ```

2. **Access the Application:**
   Open your browser and navigate to the local URL provided in the terminal (usually `http://localhost:8501`).

3. **Authenticate:**
   Create a new account via the **Register** tab or sign in via the **Login** tab.

4. **Chat and Upload:**
   - Use the sidebar to upload PDF documents. 
   - Ask questions related to the uploaded documents using the chat interface.
   - If the application cannot find the answer in the uploaded context, it will fall back to a general AI response utilizing your long-term memory context.

5. **Provide Feedback:**
   - Click **👍 (Thumbs Up)** if the response was helpful to save it to the feedback database.
   - Click **👎 (Thumbs Down)** to instruct the AI to generate a different perspective or provide more detail.
