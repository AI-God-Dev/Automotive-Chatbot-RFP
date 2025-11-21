#!/bin/bash
# Bash script to push project to GitHub
# Repository: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP

echo "=== Deploying Automotive Chatbot to GitHub ==="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "Error: Git is not installed or not in PATH"
    exit 1
fi

echo "Git found: $(git --version)"
echo ""

# Check if in correct directory
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "Error: Please run this script from the project root directory"
    exit 1
fi

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "Initializing Git repository..."
    git init
else
    echo "Git repository already initialized"
fi

# Add all files
echo ""
echo "Adding all files to staging..."
git add .

# Check if there are changes to commit
if [ -z "$(git status --porcelain)" ]; then
    echo "No changes to commit"
else
    echo ""
    echo "Creating initial commit..."
    git commit -m "Initial commit: Production-ready Automotive Chatbot

- Complete FastAPI backend with OpenAI/LangChain integration
- React frontend with modern UI/UX
- MongoDB database with vehicle knowledge base
- JWT authentication system
- Conversation management and analytics
- Docker configuration
- CI/CD pipeline setup
- Comprehensive documentation"
    
    if [ $? -eq 0 ]; then
        echo "Commit created successfully"
    else
        echo "Error: Failed to create commit"
        exit 1
    fi
fi

# Check remote
echo ""
echo "Checking remote repository..."
if git remote get-url origin &> /dev/null; then
    echo "Remote already exists: $(git remote get-url origin)"
    read -p "Update remote? (y/n): " update
    if [ "$update" = "y" ] || [ "$update" = "Y" ]; then
        git remote set-url origin https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git
        echo "Remote updated"
    fi
else
    echo "Adding remote repository..."
    git remote add origin https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git
    echo "Remote added successfully"
fi

# Set branch to main
echo ""
echo "Setting branch to main..."
git branch -M main

# Push to GitHub
echo ""
echo "Pushing to GitHub..."
echo "Repository: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git"
echo ""
echo "Note: You may be prompted for credentials"
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "=== Success! ==="
    echo "Project has been pushed to GitHub!"
    echo "View it at: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP"
else
    echo ""
    echo "=== Push Failed ==="
    echo "Please check:"
    echo "1. You have write access to the repository"
    echo "2. Your GitHub credentials are correct"
    echo "3. The repository exists and is accessible"
    echo ""
    echo "You can also push manually using:"
    echo "  git push -u origin main"
fi

