#!/bin/bash

# TruthShield AI - Deployment Script
# Supports multiple deployment platforms

set -e

echo "🚀 TruthShield AI Deployment Script"
echo "=================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if API key is set
check_api_key() {
    if [ -z "$GEMINI_API_KEY" ]; then
        print_error "GEMINI_API_KEY environment variable is not set!"
        print_warning "Get your API key from: https://aistudio.google.com/app/apikey"
        echo "Then run: export GEMINI_API_KEY='your-key-here'"
        exit 1
    fi
}

# Deploy to Vercel
deploy_vercel() {
    print_status "Deploying to Vercel..."

    if ! command -v vercel &> /dev/null; then
        print_warning "Vercel CLI not found. Installing..."
        npm install -g vercel
    fi

    vercel --prod
    print_success "Deployed to Vercel!"
}

# Deploy to Railway
deploy_railway() {
    print_status "Deploying to Railway..."

    if ! command -v railway &> /dev/null; then
        print_warning "Railway CLI not found. Installing..."
        npm install -g @railway/cli
    fi

    railway login
    railway deploy
    print_success "Deployed to Railway!"
}

# Deploy to Heroku
deploy_heroku() {
    print_status "Deploying to Heroku..."

    if ! command -v heroku &> /dev/null; then
        print_error "Heroku CLI not found. Please install it first:"
        echo "npm install -g heroku"
        exit 1
    fi

    heroku create truthshield-ai --buildpack heroku/python
    git push heroku main
    print_success "Deployed to Heroku!"
}

# Deploy to Docker
deploy_docker() {
    print_status "Building Docker image..."

    docker build -t truthshield-ai .
    docker run -d -p 5000:5000 --name truthshield-container truthshield-ai

    print_success "Docker container running on http://localhost:5000"
}

# Deploy to Netlify (Frontend only)
deploy_netlify() {
    print_status "Deploying frontend to Netlify..."

    if ! command -v netlify &> /dev/null; then
        print_warning "Netlify CLI not found. Installing..."
        npm install -g netlify-cli
    fi

    netlify deploy --prod --dir .
    print_success "Frontend deployed to Netlify!"
}

# Local development
run_local() {
    print_status "Starting local development server..."

    if [ -f "requirements.txt" ]; then
        print_status "Installing Python dependencies..."
        pip install -r requirements.txt
        python app.py
    elif [ -f "package.json" ]; then
        print_status "Installing Node.js dependencies..."
        npm install
        npm start
    else
        print_error "No requirements.txt or package.json found!"
        exit 1
    fi
}

# Show usage
show_usage() {
    echo "Usage: $0 [platform]"
    echo ""
    echo "Platforms:"
    echo "  vercel     - Deploy to Vercel"
    echo "  railway    - Deploy to Railway"
    echo "  heroku     - Deploy to Heroku"
    echo "  docker     - Build and run Docker container"
    echo "  netlify    - Deploy frontend to Netlify"
    echo "  local      - Run locally for development"
    echo ""
    echo "Examples:"
    echo "  $0 vercel"
    echo "  $0 local"
    echo ""
    echo "Make sure to set your GEMINI_API_KEY:"
    echo "  export GEMINI_API_KEY='your-api-key-here'"
}

# Main script
main() {
    case "${1:-local}" in
        "vercel")
            check_api_key
            deploy_vercel
            ;;
        "railway")
            check_api_key
            deploy_railway
            ;;
        "heroku")
            check_api_key
            deploy_heroku
            ;;
        "docker")
            check_api_key
            deploy_docker
            ;;
        "netlify")
            deploy_netlify
            ;;
        "local")
            check_api_key
            run_local
            ;;
        *)
            show_usage
            exit 1
            ;;
    esac
}

main "$@"