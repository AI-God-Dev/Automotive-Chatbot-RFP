# Automotive Chatbot Frontend

Modern, responsive React frontend for the Automotive Chatbot.

## Features

- 💬 **Interactive Chat Interface**: Beautiful, modern chat UI
- 🔐 **Authentication**: Login and registration
- 📊 **Dashboard**: Conversation history and analytics (admin)
- 🎨 **Modern Design**: Tailwind CSS with dark theme
- 📱 **Responsive**: Works on all devices
- ⚡ **Fast**: Built with Vite

## Tech Stack

- **Framework**: React 18
- **Routing**: React Router v6
- **State Management**: Zustand
- **HTTP Client**: Axios
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Markdown**: React Markdown

## Setup

1. **Install dependencies**:
```bash
npm install
```

2. **Start development server**:
```bash
npm run dev
```

The app will be available at `http://localhost:3000`

## Build for Production

```bash
npm run build
```

The built files will be in the `dist` directory.

## Environment Variables

The frontend uses a proxy configuration in `vite.config.js` to connect to the backend API. Make sure the backend is running on `http://localhost:8000`.

## Project Structure

```
src/
  ├── components/     # Reusable components
  ├── pages/          # Page components
  ├── services/       # API services
  ├── store/          # State management (Zustand)
  └── App.jsx         # Main app component
```

