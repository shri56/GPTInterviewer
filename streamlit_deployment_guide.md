# AI Interviewer - Free Deployment Guide for 200 Users

## 🎯 Overview
This guide will help you deploy the AI Interviewer application for free to conduct interviews for 200 users using Streamlit Cloud and cost-optimized AI services.

## 🚀 Deployment Options

### Option 1: Streamlit Cloud (Recommended - Completely Free)

#### Prerequisites
- GitHub account
- OpenAI API key (free tier available)

#### Step 1: Prepare Your Repository
1. Fork or clone this repository to your GitHub account
2. Ensure all files are committed

#### Step 2: Set Up Environment Variables
Create a `.streamlit/secrets.toml` file in your repository:

```toml
# OpenAI Configuration
OPENAI_API_KEY = "your-openai-api-key-here"

# Optional: AWS Polly for text-to-speech (remove if not using)
aws_access_key_id = "your-aws-access-key"
aws_secret_access_key = "your-aws-secret-key"
```

#### Step 3: Deploy to Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository and main file (`Homepage.py`)
5. Deploy!

#### Step 4: Cost Optimization for 200 Users

**OpenAI Free Tier Limits:**
- $5 credit per month (approximately 1,000 GPT-3.5-turbo requests)
- Each interview session uses ~10-15 API calls
- 200 users × 15 calls = 3,000 calls needed

**Cost-Effective Solutions:**

1. **Use Multiple Free Accounts:**
   - Create 3-4 OpenAI accounts with different email addresses
   - Each gets $5 free credit = $15-20 total free credits
   - Rotate API keys in your application

2. **Implement Usage Limits:**
   - Add session limits per user
   - Implement daily/monthly quotas
   - Use local caching for repeated questions

3. **Optimize API Usage:**
   - Reduce temperature settings (already optimized at 0.6-0.8)
   - Implement conversation length limits
   - Cache common interview questions

### Option 2: Local Deployment (Free)

#### Requirements
- Python 3.8+
- 4GB RAM minimum
- Internet connection

#### Installation
```bash
# Clone the repository
git clone <your-repo-url>
cd ai-interviewer

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export OPENAI_API_KEY="your-api-key"

# Run the application
streamlit run Homepage.py
```

### Option 3: Railway/Heroku (Free Tier)

#### Railway Deployment
1. Connect your GitHub repository to Railway
2. Set environment variables in Railway dashboard
3. Deploy automatically

#### Heroku Deployment
1. Create `Procfile`:
```
web: streamlit run Homepage.py --server.port=$PORT --server.address=0.0.0.0
```

2. Deploy using Heroku CLI or GitHub integration

## 💰 Cost Optimization Strategies

### 1. API Key Rotation System
Create a simple key rotation mechanism:

```python
# Add to app_utils.py
import os
import random

def get_openai_key():
    """Rotate between multiple OpenAI API keys"""
    keys = [
        os.getenv("OPENAI_API_KEY_1"),
        os.getenv("OPENAI_API_KEY_2"),
        os.getenv("OPENAI_API_KEY_3"),
        os.getenv("OPENAI_API_KEY_4")
    ]
    return random.choice([k for k in keys if k])
```

### 2. Implement Usage Tracking
Add usage monitoring to prevent abuse:

```python
# Add to initialization.py
def check_usage_limits():
    """Check if user has exceeded usage limits"""
    if 'usage_count' not in st.session_state:
        st.session_state.usage_count = 0
    
    if st.session_state.usage_count > 50:  # Limit per session
        st.error("Session limit reached. Please start a new session.")
        return False
    
    st.session_state.usage_count += 1
    return True
```

### 3. Cache Common Questions
Implement question caching to reduce API calls:

```python
# Add question caching
import hashlib
import json

def cache_question(job_description, question_type):
    """Cache generated questions to reduce API calls"""
    cache_key = hashlib.md5(f"{job_description}_{question_type}".encode()).hexdigest()
    
    if cache_key in st.session_state.get('question_cache', {}):
        return st.session_state.question_cache[cache_key]
    
    # Generate new question via API
    # ... existing code ...
    
    # Cache the result
    if 'question_cache' not in st.session_state:
        st.session_state.question_cache = {}
    st.session_state.question_cache[cache_key] = result
    return result
```

## 📊 Scaling for 200 Users

### Concurrent User Management
- Streamlit Cloud supports multiple concurrent users
- Implement session management
- Add user authentication if needed

### Performance Optimization
1. **Reduce API Calls:**
   - Pre-generate common interview questions
   - Use local question banks for basic scenarios
   - Implement smart caching

2. **Optimize Response Times:**
   - Use async processing where possible
   - Implement request queuing
   - Add loading indicators

3. **Resource Management:**
   - Monitor memory usage
   - Implement session cleanup
   - Use efficient data structures

## 🔧 Configuration for Free Tier

### Update initialization.py for Cost Optimization
```python
# Use cheaper models and optimize settings
llm = ChatOpenAI(
    model_name="gpt-3.5-turbo",
    temperature=0.6,
    max_tokens=150,  # Limit response length
    request_timeout=30  # Reduce timeout
)
```

### Implement Rate Limiting
```python
import time
from datetime import datetime, timedelta

class RateLimiter:
    def __init__(self, max_requests=100, time_window=3600):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
    
    def can_make_request(self):
        now = datetime.now()
        # Remove old requests
        self.requests = [req for req in self.requests 
                        if now - req < timedelta(seconds=self.time_window)]
        
        if len(self.requests) < self.max_requests:
            self.requests.append(now)
            return True
        return False
```

## 📈 Monitoring and Analytics

### Add Basic Analytics
```python
# Track usage for optimization
def log_usage(user_id, interview_type, duration):
    """Log usage for analytics and optimization"""
    usage_data = {
        'user_id': user_id,
        'interview_type': interview_type,
        'duration': duration,
        'timestamp': datetime.now().isoformat()
    }
    
    # Store in session state or local file
    if 'usage_log' not in st.session_state:
        st.session_state.usage_log = []
    st.session_state.usage_log.append(usage_data)
```

## 🎯 Recommended Setup for 200 Users

### Phase 1: Initial Deployment (Free)
1. Deploy on Streamlit Cloud
2. Use single OpenAI API key with free tier
3. Implement basic usage limits
4. Test with 10-20 users

### Phase 2: Scale Up (Minimal Cost)
1. Add multiple OpenAI accounts
2. Implement key rotation
3. Add caching and optimization
4. Scale to 50-100 users

### Phase 3: Full Scale (Low Cost)
1. Implement advanced caching
2. Add local question banks
3. Optimize all API calls
4. Scale to 200 users

## 💡 Additional Free Alternatives

### 1. Use Local LLMs
- Deploy with Ollama (free local LLMs)
- Use models like Llama 2 or Mistral
- Completely eliminate API costs

### 2. Hybrid Approach
- Use local models for basic questions
- Use OpenAI only for complex scenarios
- Implement fallback mechanisms

### 3. Community Resources
- Leverage open-source interview question databases
- Use pre-trained models for specific domains
- Implement rule-based interview logic

## 🚨 Important Notes

1. **Free Tier Limits:**
   - OpenAI: $5/month per account
   - Streamlit Cloud: Unlimited usage
   - AWS Polly: 5 million characters/month free

2. **Best Practices:**
   - Monitor usage closely
   - Implement proper error handling
   - Add user feedback mechanisms
   - Regular cost reviews

3. **Scaling Considerations:**
   - Start small and scale gradually
   - Monitor performance metrics
   - Implement proper session management
   - Add user authentication if needed

This setup will allow you to conduct interviews for 200 users with minimal to zero cost while maintaining good performance and user experience.