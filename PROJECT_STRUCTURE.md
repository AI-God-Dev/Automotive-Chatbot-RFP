# Project Structure

Complete overview of the Automotive Chatbot project structure.

```
automotive-chatbot/
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI application entry point
│   │   ├── api/               # API layer
│   │   │   ├── __init__.py
│   │   │   ├── dependencies.py # Authentication & dependencies
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── router.py  # Main API router
│   │   │       └── endpoints/ # API endpoints
│   │   │           ├── __init__.py
│   │   │           ├── auth.py      # Authentication endpoints
│   │   │           ├── chat.py      # Chat endpoints
│   │   │           ├── vehicles.py  # Vehicle endpoints
│   │   │           ├── conversations.py # Conversation endpoints
│   │   │           ├── analytics.py # Analytics endpoints
│   │   │           └── users.py     # User management endpoints
│   │   ├── core/              # Core configuration
│   │   │   ├── __init__.py
│   │   │   ├── config.py      # Application settings
│   │   │   └── database.py    # Database connection & setup
│   │   ├── models/            # Pydantic models
│   │   │   ├── __init__.py
│   │   │   ├── user.py        # User models
│   │   │   ├── chat.py        # Chat models
│   │   │   └── vehicle.py     # Vehicle models
│   │   ├── services/          # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── chatbot_service.py      # Main chatbot service
│   │   │   ├── ai_service.py          # AI/OpenAI integration
│   │   │   └── knowledge_base_service.py # Knowledge base service
│   │   ├── middleware/        # Custom middleware
│   │   │   ├── __init__.py
│   │   │   └── logging_middleware.py   # Request logging
│   │   └── scripts/           # Utility scripts
│   │       └── seed_vehicles.py # Database seeding script
│   ├── .env.example           # Environment variables template
│   ├── .gitignore
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile             # Docker configuration
│   └── README.md              # Backend documentation
│
├── frontend/                   # React Frontend
│   ├── src/
│   │   ├── components/        # Reusable components
│   │   │   └── Layout.jsx     # Main layout component
│   │   ├── pages/             # Page components
│   │   │   ├── ChatPage.jsx   # Main chat interface
│   │   │   ├── LoginPage.jsx  # Login page
│   │   │   ├── RegisterPage.jsx # Registration page
│   │   │   └── DashboardPage.jsx # Dashboard (admin)
│   │   ├── services/          # API services
│   │   │   └── api.js         # Axios API client
│   │   ├── store/             # State management
│   │   │   └── authStore.js   # Authentication store (Zustand)
│   │   ├── App.jsx            # Main app component
│   │   ├── main.jsx           # React entry point
│   │   └── index.css          # Global styles
│   ├── index.html             # HTML template
│   ├── package.json           # Node.js dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── tailwind.config.js     # Tailwind CSS configuration
│   ├── postcss.config.js      # PostCSS configuration
│   ├── .gitignore
│   ├── Dockerfile             # Docker configuration
│   └── README.md              # Frontend documentation
│
├── .github/                    # GitHub workflows
│   └── workflows/
│       └── ci.yml             # CI/CD pipeline
│
├── docker-compose.yml         # Docker Compose configuration
├── .gitignore                 # Git ignore rules
├── README.md                  # Main project documentation
├── SETUP.md                   # Setup guide
├── CONTRIBUTING.md            # Contribution guidelines
├── LICENSE                    # MIT License
└── PROJECT_STRUCTURE.md       # This file

```

## Key Directories

### Backend (`backend/`)

- **`app/main.py`**: FastAPI application initialization and configuration
- **`app/api/`**: REST API endpoints organized by version
- **`app/core/`**: Core functionality (config, database)
- **`app/models/`**: Pydantic models for data validation
- **`app/services/`**: Business logic and AI integration
- **`app/middleware/`**: Custom middleware for logging, etc.
- **`app/scripts/`**: Utility scripts for database seeding

### Frontend (`frontend/`)

- **`src/components/`**: Reusable React components
- **`src/pages/`**: Page-level components
- **`src/services/`**: API client and services
- **`src/store/`**: Zustand state management stores

## Technology Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB (Motor async driver)
- **AI**: OpenAI + LangChain
- **Authentication**: JWT (python-jose)
- **Validation**: Pydantic v2

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Routing**: React Router v6
- **HTTP Client**: Axios

## API Structure

The API is versioned under `/api/v1/`:

- **Authentication**: `/api/v1/auth/`
- **Chat**: `/api/v1/chat/`
- **Vehicles**: `/api/v1/vehicles/`
- **Conversations**: `/api/v1/conversations/`
- **Analytics**: `/api/v1/analytics/`
- **Users**: `/api/v1/users/`

## Database Collections

- **users**: User accounts and authentication
- **conversations**: Chat conversations
- **messages**: Individual chat messages
- **vehicles**: Vehicle knowledge base
- **analytics**: Analytics and statistics

## Environment Variables

See `.env.example` files in both `backend/` and `frontend/` directories for required environment variables.

## Getting Started

Refer to `SETUP.md` for detailed setup instructions.

