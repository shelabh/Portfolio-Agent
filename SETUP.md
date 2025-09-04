# Portfolio Agent Setup Guide

This guide will help you set up the Portfolio Agent with Neon DB and WebSocket integration.

## Prerequisites

- Python 3.11+
- Neon DB account (free tier available)
- OpenAI API key (for embeddings and LLM)

## 1. Neon DB Setup

### Create Neon Database
1. Go to [Neon Console](https://console.neon.tech/)
2. Create a new project
3. Copy the connection string (it looks like: `postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/neondb`)

### Install pgvector Extension
Neon supports pgvector out of the box, so no additional setup is needed.

## 2. Environment Configuration

### Backend Environment
1. Copy `backend/env.example` to `backend/.env`
2. Update the following variables:

```bash
# Neon DB (replace with your actual connection string)
DATABASE_URL=postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/neondb

# OpenAI API Key
OPENAI_API_KEY=your_openai_api_key_here

# Choose your LLM provider
LLM_PROVIDER=openai  # or 'vllm' if you have a local vLLM server
```

### AI-Agent Environment
1. Copy `ai-agent/.env.example` to `ai-agent/.env` (create if doesn't exist)
2. Use the same configuration as backend

## 3. Database Setup

Run the Neon DB setup script:

```bash
cd backend
python setup_neon.py
```

This will:
- Install the pgvector extension
- Create the `documents` table
- Set up vector similarity indexes

## 4. Install Dependencies

### Backend
```bash
cd backend
pip install -r app/requirements.txt
```

### AI-Agent
```bash
cd ai-agent
pip install -r requirements.txt
```

## 5. Test the Setup

### Start the Backend Server
```bash
cd backend
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Test WebSocket Integration
```bash
cd backend
python test_websocket.py
```

## 6. Frontend Integration

### WebSocket Connection
Connect to: `ws://localhost:8000/api/ws/chat/{session_id}`

### Message Format
```javascript
// Send message
{
  "message": "What can you tell me about your portfolio?",
  "user_id": "user-123",
  "metadata": {"source": "frontend"}
}

// Receive response
{
  "type": "response",
  "data": {
    "final_answer": "I'm Shelabh's portfolio assistant...",
    "retrieved": [...],
    "note_id": "note-abc123"
  }
}
```

### HTTP Alternative
If you prefer HTTP over WebSocket:
```bash
curl -X POST http://localhost:8000/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "session-123",
    "user_id": "user-123", 
    "message": "Tell me about your experience"
  }'
```

## 7. Document Ingestion

To add documents to your RAG knowledge base:

```bash
curl -X POST http://localhost:8000/api/ingest/doc \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Your document content here...",
    "metadata": {"source": "resume", "type": "experience"},
    "id": "doc-123"
  }'
```

## 8. Architecture Overview

```
Frontend (WebSocket) → Backend API → Session Manager → AI-Agent RAG Pipeline
                                                           ↓
                    Neon DB (Vector Store) ← Retriever Agent ← Router Agent
```

## Troubleshooting

### Common Issues

1. **Import Error**: Make sure both `backend` and `ai-agent` are in the same parent directory
2. **Database Connection**: Verify your Neon DB connection string
3. **WebSocket Connection**: Ensure backend server is running on port 8000
4. **Missing Dependencies**: Run `pip install -r requirements.txt` in both directories

### Logs
- Backend logs: Check terminal where you started the server
- Database logs: Check Neon Console for connection issues

## Next Steps

1. **Add Documents**: Ingest your portfolio content using the `/api/ingest/doc` endpoint
2. **Customize Persona**: Update the persona prompt in `ai-agent/config.py`
3. **Add Tools**: Implement additional tools in `ai-agent/agents/tools/`
4. **Deploy**: Use the provided Dockerfile for containerized deployment
