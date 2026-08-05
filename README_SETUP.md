# AI Project Evaluator - Setup Instructions

## Prerequisites

- Python 3.10+
- Node.js 18+
- API keys for at least one AI provider (OpenAI, Gemini, or Anthropic)

## Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Add your API keys:
     ```bash
     cp .env.example .env
     # Edit .env and add your API keys
     ```

5. Run the backend server:
   ```bash
   python main.py
   ```
   The API will be available at `http://localhost:8000`
   API docs: `http://localhost:8000/docs`

## Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```
   The app will be available at `http://localhost:3000`

## Agent Configuration

To change which AI provider each agent uses, edit `config/agents.yaml`:

```yaml
agents:
  document_parser:
    provider: openai  # Change to gemini, anthropic, local, or custom_api
    model: gpt-4o
    api_key_env: OPENAI_API_KEY
```

Supported providers:
- `openai` - OpenAI GPT models
- `gemini` - Google Gemini models
- `anthropic` - Anthropic Claude models
- `local` - Local Ollama models
- `custom_api` - Custom API endpoint

## Usage

1. Open the frontend at `http://localhost:3000`
2. Upload a project document (PDF, DOCX, TXT, or MD)
3. Click "Upload & Parse" to extract text
4. Optionally add company context for RAG
5. Click "Evaluate Project" to run the multi-agent evaluation
6. View the report in the tabs
7. Download the report as Markdown

## API Endpoints

- `POST /upload/document` - Upload and parse a document
- `POST /evaluate/project` - Evaluate a project (without RAG)
- `POST /evaluate/project-with-rag` - Evaluate with company context (RAG)
- `GET /config/agents` - View current agent configuration
