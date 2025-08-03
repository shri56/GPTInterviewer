"""
Cost Optimization Module for AI Interviewer
Implements strategies to reduce API costs for 200 users
"""

import os
import random
import hashlib
import json
import time
from datetime import datetime, timedelta
import streamlit as st
from typing import List, Dict, Optional

class CostOptimizer:
    """Manages cost optimization strategies for the AI Interviewer"""
    
    def __init__(self):
        self.rate_limiter = RateLimiter(max_requests=100, time_window=3600)
        self.question_cache = {}
        self.usage_log = []
    
    def get_openai_key(self) -> str:
        """Rotate between multiple OpenAI API keys to maximize free tier usage"""
        keys = [
            os.getenv("OPENAI_API_KEY_1"),
            os.getenv("OPENAI_API_KEY_2"), 
            os.getenv("OPENAI_API_KEY_3"),
            os.getenv("OPENAI_API_KEY_4"),
            os.getenv("OPENAI_API_KEY")  # Fallback to original key
        ]
        
        # Filter out None values and return random key
        valid_keys = [k for k in keys if k]
        if not valid_keys:
            raise ValueError("No valid OpenAI API keys found")
        
        return random.choice(valid_keys)
    
    def check_usage_limits(self) -> bool:
        """Check if current session has exceeded usage limits"""
        if 'usage_count' not in st.session_state:
            st.session_state.usage_count = 0
        
        # Limit to 50 API calls per session
        if st.session_state.usage_count >= 50:
            st.error("⚠️ Session limit reached (50 API calls). Please refresh to start a new session.")
            return False
        
        # Check daily limits
        if not self.rate_limiter.can_make_request():
            st.error("⚠️ Daily API limit reached. Please try again tomorrow.")
            return False
        
        st.session_state.usage_count += 1
        return True
    
    def cache_question(self, job_description: str, question_type: str, question: str) -> str:
        """Cache generated questions to reduce API calls"""
        cache_key = hashlib.md5(f"{job_description}_{question_type}".encode()).hexdigest()
        
        if cache_key in self.question_cache:
            return self.question_cache[cache_key]
        
        # Store new question in cache
        self.question_cache[cache_key] = question
        return question
    
    def log_usage(self, user_id: str, interview_type: str, duration: int, api_calls: int):
        """Log usage for analytics and optimization"""
        usage_data = {
            'user_id': user_id,
            'interview_type': interview_type,
            'duration': duration,
            'api_calls': api_calls,
            'timestamp': datetime.now().isoformat()
        }
        
        self.usage_log.append(usage_data)
        
        # Store in session state for persistence
        if 'usage_log' not in st.session_state:
            st.session_state.usage_log = []
        st.session_state.usage_log.append(usage_data)
    
    def get_usage_stats(self) -> Dict:
        """Get usage statistics for monitoring"""
        if not self.usage_log:
            return {"total_sessions": 0, "total_api_calls": 0, "avg_duration": 0}
        
        total_sessions = len(self.usage_log)
        total_api_calls = sum(log['api_calls'] for log in self.usage_log)
        avg_duration = sum(log['duration'] for log in self.usage_log) / total_sessions
        
        return {
            "total_sessions": total_sessions,
            "total_api_calls": total_api_calls,
            "avg_duration": round(avg_duration, 2)
        }

class RateLimiter:
    """Implements rate limiting to prevent API abuse"""
    
    def __init__(self, max_requests: int = 100, time_window: int = 3600):
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
    
    def can_make_request(self) -> bool:
        """Check if a new request can be made within rate limits"""
        now = datetime.now()
        
        # Remove old requests outside the time window
        self.requests = [req for req in self.requests 
                        if now - req < timedelta(seconds=self.time_window)]
        
        if len(self.requests) < self.max_requests:
            self.requests.append(now)
            return True
        
        return False

class QuestionBank:
    """Local question bank to reduce API calls for common scenarios"""
    
    def __init__(self):
        self.questions = {
            "behavioral": [
                "Tell me about a time when you had to work with a difficult team member.",
                "Describe a situation where you had to meet a tight deadline.",
                "Give me an example of when you had to learn something new quickly.",
                "Tell me about a time when you failed and what you learned from it.",
                "Describe a situation where you had to persuade someone to see your point of view."
            ],
            "professional": [
                "What are your greatest technical strengths?",
                "How do you stay updated with the latest technology trends?",
                "Describe a challenging technical problem you solved.",
                "What programming languages are you most comfortable with?",
                "How do you approach debugging complex issues?"
            ],
            "resume": [
                "Walk me through your most recent project experience.",
                "What was your role in your last team project?",
                "How did you contribute to improving processes at your previous job?",
                "What metrics or KPIs did you track in your previous role?",
                "Tell me about a time when you had to learn a new technology quickly."
            ]
        }
    
    def get_random_question(self, category: str) -> str:
        """Get a random question from the local bank"""
        if category in self.questions:
            return random.choice(self.questions[category])
        return "Tell me about yourself and your background."

def optimize_openai_config():
    """Return optimized OpenAI configuration for cost reduction"""
    return {
        "model_name": "gpt-3.5-turbo",
        "temperature": 0.6,
        "max_tokens": 150,  # Limit response length
        "request_timeout": 30,  # Reduce timeout
        "frequency_penalty": 0.1,  # Reduce repetition
        "presence_penalty": 0.1
    }

def create_free_tier_config():
    """Create configuration optimized for free tier usage"""
    config = {
        "max_sessions_per_day": 50,
        "max_api_calls_per_session": 15,
        "session_timeout_minutes": 30,
        "enable_caching": True,
        "use_local_questions": True,
        "api_key_rotation": True
    }
    return config

# Global cost optimizer instance
cost_optimizer = CostOptimizer()
question_bank = QuestionBank()