# Automotive Chatbot - Production Ready

A professional, production-ready automotive chatbot built with FastAPI (backend) and React (frontend), powered by OpenAI and LangChain.

**Repository**: [https://github.com/AI-God-Dev/Automotive-Chatbot-RFP](https://github.com/AI-God-Dev/Automotive-Chatbot-RFP)

## 🚀 Features

- 🤖 **AI-Powered Chatbot**: Integrated with OpenAI GPT models via LangChain
- 🚗 **Vehicle Knowledge Base**: Comprehensive vehicle database and search
- 💬 **Conversation Management**: Full conversation history and context
- 🔐 **Authentication**: JWT-based user authentication
- 📊 **Analytics Dashboard**: Conversation analytics and statistics (admin)
- 🎨 **Modern UI**: Beautiful, responsive React frontend with Tailwind CSS
- 🔍 **Full-text Search**: Vehicle search capabilities
- 📱 **Responsive Design**: Works on all devices

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB (with Motor async driver)
- **AI**: OpenAI + LangChain
- **Authentication**: JWT (python-jose)
- **Validation**: Pydantic v2
- **Logging**: Loguru

### Frontend
- **Framework**: React 18
- **Routing**: React Router v6
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Markdown**: React Markdown
- **Build Tool**: Vite

## 📦 Project Structure

```
.
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── api/         # API endpoints
│   │   ├── core/        # Core configuration
│   │   ├── models/      # Pydantic models
│   │   ├── services/    # Business logic
│   │   └── middleware/  # Custom middleware
│   ├── requirements.txt
│   └── README.md
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # Reusable components
│   │   ├── pages/       # Page components
│   │   ├── services/    # API services
│   │   └── store/       # State management
│   ├── package.json
│   └── README.md
└── README.md           # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- MongoDB 6.0+
- OpenAI API key

### Backend Setup

1. **Navigate to backend directory**:
```bash
cd backend
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. **Start MongoDB** (if running locally):
```bash
mongod
```

6. **Run the backend server**:
```bash
python -m app.main
# Or with uvicorn:
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Start development server**:
```bash
npm run dev
```

The app will be available at `http://localhost:3000`

## 🔧 Configuration

### Backend Environment Variables

Create a `.env` file in the `backend/` directory:

```env
# Server
DEBUG=False
HOST=0.0.0.0
PORT=8000

# Security
SECRET_KEY=your-secret-key-change-in-production

# Database
DATABASE_URL=mongodb://localhost:27017/automotive_chatbot
REDIS_URL=redis://localhost:6379/0

# OpenAI
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-4-turbo-preview
OPENAI_TEMPERATURE=0.7
```

### Frontend Configuration

The frontend uses a proxy configured in `vite.config.js` to connect to the backend API at `http://localhost:8000`.

## 📚 API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

## 🎯 API Endpoints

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

## 🔐 Authentication

The API uses JWT tokens for authentication. After login, include the token in the Authorization header:

```
Authorization: Bearer <your-token>
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🏗️ Production Deployment

### Backend

1. Set `DEBUG=False` in environment
2. Use a strong `SECRET_KEY`
3. Configure production MongoDB connection
4. Set up reverse proxy (nginx)
5. Use process manager (systemd, supervisor, etc.)
6. Enable HTTPS/SSL

### Frontend

1. Build for production:
```bash
npm run build
```

2. Serve the `dist` directory using nginx or any static file server

## 📝 Usage Examples

### Create a User
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "password123",
    "full_name": "Test User"
  }'
```

### Send a Chat Message
```bash
curl -X POST http://localhost:8000/api/v1/chat/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{
    "message": "What vehicles do you recommend for a family?"
  }'
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- OpenAI for the powerful language models
- LangChain for the AI orchestration
- React and Vite for the modern frontend

## 📞 Support

For issues and questions, please open an issue on GitHub.

---

**Built with ❤️ for the automotive industry**

