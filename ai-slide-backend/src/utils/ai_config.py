"""
AI Configuration and API Keys
Manages different AI model configurations and API integrations
"""

import os
import openai
import google.generativeai as genai

# API Keys (from user documentation)
DEEPSEEK_R1_KEY = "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"
DEEPSEEK_V3_KEY = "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"
GEMINI_KEY = "AIzaSyBAwXX3TXM7KRvML06xTHqGtBEXk9El-1w"

# Configure APIs
genai.configure(api_key=GEMINI_KEY)

# AI Model Configurations
AI_MODELS = {
    'gemini': {
        'name': 'Gemini Pro',
        'type': 'google',
        'model_id': 'gemini-pro',
        'api_key': GEMINI_KEY,
        'max_tokens': 4000,
        'temperature': 0.7
    },
    'deepseek-r1': {
        'name': 'DeepSeek R1',
        'type': 'openrouter',
        'model_id': 'deepseek/deepseek-r1',
        'api_key': DEEPSEEK_R1_KEY,
        'base_url': 'https://openrouter.ai/api/v1',
        'max_tokens': 4000,
        'temperature': 0.7
    },
    'deepseek-v3': {
        'name': 'DeepSeek V3',
        'type': 'openrouter',
        'model_id': 'deepseek/deepseek-chat-v3-0324:free',
        'api_key': DEEPSEEK_V3_KEY,
        'base_url': 'https://openrouter.ai/api/v1',
        'max_tokens': 4000,
        'temperature': 0.7
    }
}

def get_model_config(model_name):
    """Get configuration for a specific AI model"""
    return AI_MODELS.get(model_name, AI_MODELS['gemini'])

def get_available_models():
    """Get list of available AI models"""
    return list(AI_MODELS.keys())