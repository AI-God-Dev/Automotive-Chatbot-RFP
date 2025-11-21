# Setup Guide

Complete setup instructions for the Automotive Chatbot.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
- **Node.js 18+**: [Download Node.js](https://nodejs.org/)
- **MongoDB 6.0+**: [Download MongoDB](https://www.mongodb.com/try/download/community)
- **Git**: [Download Git](https://git-scm.com/downloads)
- **OpenAI API Key**: [Get API Key](https://platform.openai.com/api-keys)

## Step-by-Step Setup

### 1. Clone the Repository (if applicable)

```bash
git clone <repository-url>
cd automotive-chatbot
```

### 2. Backend Setup

#### 2.1 Navigate to Backend Directory

```bash
cd backend
```

#### 2.2 Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2.3 Install Dependencies

```bash
pip install -r requirements.txt
```

#### 2.4 Configure Environment Variables

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and update the following:
- `SECRET_KEY`: Generate a strong random key (you can use `openssl rand -hex 32`)
- `OPENAI_API_KEY`: Your OpenAI API key
- `DATABASE_URL`: MongoDB connection string (default: `mongodb://localhost:27017/automotive_chatbot`)

#### 2.5 Start MongoDB

**Windows:**
```bash
mongod
```

**macOS (with Homebrew):**
```bash
brew services start mongodb-community
```

**Linux:**
```bash
sudo systemctl start mongod
```

Or use MongoDB Compass/GUI tool.

#### 2.6 Seed Sample Data (Optional)

```bash
python -m app.scripts.seed_vehicles
```

#### 2.7 Run the Backend Server

```bash
python -m app.main
```

Or with auto-reload:
```bash
uvicorn app.main:app --reload
```

The backend API will be available at `http://localhost:8000`

Verify it's working by visiting `http://localhost:8000/api/docs`

### 3. Frontend Setup

#### 3.1 Navigate to Frontend Directory

Open a new terminal window:

```bash
cd frontend
```

#### 3.2 Install Dependencies

```bash
npm install
```

#### 3.3 Start the Development Server

```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 4. Verify Installation

1. **Backend Health Check**: Visit `http://localhost:8000/health`
2. **Frontend**: Visit `http://localhost:3000`
3. **API Documentation**: Visit `http://localhost:8000/api/docs`

### 5. Create Your First User

1. Go to `http://localhost:3000/register`
2. Fill in the registration form
3. Log in with your credentials
4. Start chatting!

## Using Docker (Alternative)

If you prefer Docker, use Docker Compose:

### 1. Build and Start Services

```bash
docker-compose up -d
```

### 2. Seed Database

```bash
docker-compose exec backend python -m app.scripts.seed_vehicles
```

### 3. Access Services

- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`
- MongoDB: `localhost:27017`
- Redis: `localhost:6379`

### 4. View Logs

```bash
docker-compose logs -f
```

### 5. Stop Services

```bash
docker-compose down
```

## Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Change PORT in .env file
PORT=8001
```

**MongoDB connection error:**
- Ensure MongoDB is running: `mongod --version`
- Check DATABASE_URL in `.env`
- Verify MongoDB is accessible: `mongosh`

**OpenAI API errors:**
- Verify your API key is correct
- Check your OpenAI account has credits
- Ensure the API key has proper permissions

### Frontend Issues

**Port 3000 already in use:**
```bash
# Vite will automatically use next available port
# Or specify port: npm run dev -- --port 3001
```

**API connection errors:**
- Ensure backend is running on port 8000
- Check CORS settings in backend
- Verify API URL in `vite.config.js`

### Database Issues

**Collection not found:**
- Run the seed script: `python -m app.scripts.seed_vehicles`
- Collections are created automatically on first use

**Connection timeout:**
- Check MongoDB is running
- Verify network connectivity
- Check firewall settings

## Production Deployment

For production deployment, see the main README.md for detailed instructions.

## Next Steps

1. Customize the vehicle knowledge base
2. Configure your OpenAI model preferences
3. Set up analytics and monitoring
4. Configure authentication settings
5. Deploy to your hosting platform

## Support

If you encounter issues:
1. Check the logs in `backend/logs/app.log`
2. Review error messages in the browser console (F12)
3. Check the API documentation at `/api/docs`
4. Open an issue on GitHub

---

Happy coding! 🚗💬

