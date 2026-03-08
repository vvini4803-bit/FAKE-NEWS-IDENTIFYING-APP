# TruthShield AI - Deployment Guide

## 🚀 Quick Deployment Options

### 1. **Vercel** (Recommended - Free & Easy)
```bash
# Install Vercel CLI
npm install -g vercel

# Login to Vercel
vercel login

# Deploy
vercel --prod

# Your site will be live at: https://your-project.vercel.app
```

### 2. **Railway** (Great for Full-Stack)
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Deploy
railway deploy

# Get your URL
railway domain
```

### 3. **Heroku** (Classic Choice)
```bash
# Install Heroku CLI
npm install -g heroku

# Login
heroku login

# Create app
heroku create truthshield-ai

# Set environment variables
heroku config:set GEMINI_API_KEY="your-api-key"

# Deploy
git push heroku main
```

### 4. **Docker** (Containerized)
```bash
# Build image
docker build -t truthshield-ai .

# Run container
docker run -p 5000:5000 truthshield-ai

# Access at: http://localhost:5000
```

### 5. **Netlify** (Frontend Only)
```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy frontend
netlify deploy --prod --dir .

# For full app, use Netlify Functions
```

## 🔧 Environment Setup

### Required Environment Variables
```bash
# Get from: https://aistudio.google.com/app/apikey
GEMINI_API_KEY=your-gemini-api-key-here

# Optional
PORT=5000
NODE_ENV=production
```

### Setting Environment Variables

**Vercel:**
```bash
vercel env add GEMINI_API_KEY
```

**Railway:**
```bash
railway variables set GEMINI_API_KEY=your-key
```

**Heroku:**
```bash
heroku config:set GEMINI_API_KEY=your-key
```

## 🌐 Custom Domain

### Vercel
```bash
vercel domains add yourdomain.com
```

### Railway
```bash
railway domain
# Follow the prompts
```

### Heroku
```bash
heroku domains:add www.yourdomain.com
```

## 📊 Performance Optimization

### Vercel
- Automatic scaling
- Edge network
- Built-in CDN

### Railway
- Automatic HTTPS
- Global CDN
- Database integration

### Heroku
- Dyno scaling
- Add-ons marketplace
- Custom buildpacks

## 🔍 Testing Your Deployment

### Health Check
```bash
curl https://your-domain.com/health
```

### API Test
```bash
curl -X POST https://your-domain.com/detect \
  -H "Content-Type: application/json" \
  -d '{
    "text": "Test news",
    "account": "cnn",
    "platform": "twitter"
  }'
```

## 🛠️ Troubleshooting

### Common Issues

**API Key Not Set:**
```bash
# Check environment variables
echo $GEMINI_API_KEY
```

**Port Issues:**
```bash
# Use PORT environment variable
export PORT=5000
```

**CORS Errors:**
- Check your deployment platform's CORS settings
- Add allowed origins in your backend

**Build Failures:**
- Check logs: `vercel logs`
- Ensure all dependencies are in requirements.txt/package.json

## 📞 Support

- **Documentation**: [README.md](README.md)
- **Issues**: Create GitHub issue
- **Email**: support@truthshield.ai

---

**Happy deploying! 🎉**