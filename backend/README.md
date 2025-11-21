# Automotive Chatbot Backend API

Professional, production-ready backend API for an automotive chatbot.

## Features

- 🤖 **AI-Powered Chatbot**: Integrated with OpenAI GPT models via LangChain
- 🚗 **Vehicle Knowledge Base**: Comprehensive vehicle database and search
- 💬 **Conversation Management**: Full conversation history and context
- 🔐 **Authentication**: JWT-based user authentication
- 📊 **Analytics**: Conversation analytics and statistics
- 🚀 **FastAPI**: Modern, fast Python web framework
- 📝 **MongoDB**: Scalable NoSQL database
- 🔍 **Full-text Search**: Vehicle search capabilities

## Tech Stack

- **Framework**: FastAPI
- **Database**: MongoDB (with Motor async driver)
- **AI**: OpenAI + LangChain
- **Authentication**: JWT (python-jose)
- **Validation**: Pydantic v2

## Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. **Start MongoDB** (if running locally):
```bash
mongod
```

4. **Run the server**:
```bash
python -m app.main
# Or with uvicorn directly:
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## Environment Variables

See `.env.example` for all available configuration options.

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get token
- `GET /api/v1/auth/me` - Get current user

### Chat
- `POST /api/v1/chat/` - Send message to chatbot
- `GET /api/v1/chat/suggestions` - Get suggested questions

### Vehicles
- `GET /api/v1/vehicles/` - Search vehicles
- `GET /api/v1/vehicles/{id}` - Get vehicle details
- `POST /api/v1/vehicles/` - Create vehicle (admin)
- `GET /api/v1/vehicles/makes/list` - Get all makes

### Conversations
- `GET /api/v1/conversations/` - Get user conversations
- `GET /api/v1/conversations/{id}` - Get conversation with messages
- `DELETE /api/v1/conversations/{id}` - Delete conversation

### Analytics
- `GET /api/v1/analytics/stats` - Get analytics (admin)

## Development

```bash
# Install development dependencies
pip install -r requirements.txt

# Run with auto-reload
uvicorn app.main:app --reload

# Run tests (when implemented)
pytest
```

## Production Deployment

1. Set `DEBUG=False` in environment
2. Use a strong `SECRET_KEY`
3. Configure production MongoDB connection
4. Set up reverse proxy (nginx)
5. Use process manager (systemd, supervisor, etc.)
6. Enable HTTPS/SSL

