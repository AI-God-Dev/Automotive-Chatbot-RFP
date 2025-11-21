# PowerShell script to push project to GitHub
# Repository: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP

Write-Host "=== Deploying Automotive Chatbot to GitHub ===" -ForegroundColor Cyan
Write-Host ""

# Check if git is installed
try {
    $gitVersion = git --version
    Write-Host "Git found: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "Error: Git is not installed or not in PATH" -ForegroundColor Red
    exit 1
}

# Check if in correct directory
if (-not (Test-Path "backend") -or -not (Test-Path "frontend")) {
    Write-Host "Error: Please run this script from the project root directory" -ForegroundColor Red
    exit 1
}

# Initialize git if needed
if (-not (Test-Path .git)) {
    Write-Host "Initializing Git repository..." -ForegroundColor Yellow
    git init
} else {
    Write-Host "Git repository already initialized" -ForegroundColor Green
}

# Add all files
Write-Host ""
Write-Host "Adding all files to staging..." -ForegroundColor Yellow
git add .

# Check if there are changes to commit
$status = git status --porcelain
if ([string]::IsNullOrWhiteSpace($status)) {
    Write-Host "No changes to commit" -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "Creating initial commit..." -ForegroundColor Yellow
    $commitMessage = @"
Initial commit: Production-ready Automotive Chatbot

- Complete FastAPI backend with OpenAI/LangChain integration
- React frontend with modern UI/UX
- MongoDB database with vehicle knowledge base
- JWT authentication system
- Conversation management and analytics
- Docker configuration
- CI/CD pipeline setup
- Comprehensive documentation
"@
    
    git commit -m $commitMessage
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Commit created successfully" -ForegroundColor Green
    } else {
        Write-Host "Error: Failed to create commit" -ForegroundColor Red
        exit 1
    }
}

# Check remote
Write-Host ""
Write-Host "Checking remote repository..." -ForegroundColor Yellow
$remoteExists = git remote get-url origin 2>$null

if ($remoteExists) {
    Write-Host "Remote already exists: $remoteExists" -ForegroundColor Yellow
    $update = Read-Host "Update remote? (y/n)"
    if ($update -eq "y" -or $update -eq "Y") {
        git remote set-url origin https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git
        Write-Host "Remote updated" -ForegroundColor Green
    }
} else {
    Write-Host "Adding remote repository..." -ForegroundColor Yellow
    git remote add origin https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git
    Write-Host "Remote added successfully" -ForegroundColor Green
}

# Set branch to main
Write-Host ""
Write-Host "Setting branch to main..." -ForegroundColor Yellow
git branch -M main

# Push to GitHub
Write-Host ""
Write-Host "Pushing to GitHub..." -ForegroundColor Yellow
Write-Host "Repository: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP.git" -ForegroundColor Cyan
Write-Host ""
Write-Host "Note: You may be prompted for credentials" -ForegroundColor Yellow
Write-Host ""

git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "=== Success! ===" -ForegroundColor Green
    Write-Host "Project has been pushed to GitHub!" -ForegroundColor Green
    Write-Host "View it at: https://github.com/AI-God-Dev/Automotive-Chatbot-RFP" -ForegroundColor Cyan
} else {
    Write-Host ""
    Write-Host "=== Push Failed ===" -ForegroundColor Red
    Write-Host "Please check:" -ForegroundColor Yellow
    Write-Host "1. You have write access to the repository" -ForegroundColor Yellow
    Write-Host "2. Your GitHub credentials are correct" -ForegroundColor Yellow
    Write-Host "3. The repository exists and is accessible" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "You can also push manually using:" -ForegroundColor Yellow
    Write-Host "  git push -u origin main" -ForegroundColor Cyan
}

