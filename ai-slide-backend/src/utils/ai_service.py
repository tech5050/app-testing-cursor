"""
AI Service for Slide Generation
Handles API calls to different AI models and content generation
"""

import json
import requests
import google.generativeai as genai
from openai import OpenAI
from utils.ai_config import get_model_config, AI_MODELS
from utils.prompts import (
    get_outline_generation_prompt, 
    get_slide_content_prompt,
    get_offline_template,
    OFFLINE_TEMPLATES
)

class AIService:
    def __init__(self):
        self.clients = {}
        self._setup_clients()
    
    def _setup_clients(self):
        """Setup API clients for different AI models"""
        # Setup OpenRouter clients for DeepSeek models
        for model_name in ['deepseek-r1', 'deepseek-v3']:
            config = get_model_config(model_name)
            self.clients[model_name] = OpenAI(
                api_key=config['api_key'],
                base_url=config['base_url']
            )
        
        # Gemini is configured globally in ai_config.py
    
    def generate_presentation_outline(self, topic, model_name='gemini', online_mode=True):
        """Generate a presentation outline using AI"""
        if not online_mode:
            return self._generate_offline_outline(topic)
        
        try:
            prompt = get_outline_generation_prompt(topic)
            
            if model_name == 'gemini':
                return self._call_gemini(prompt)
            else:
                return self._call_openrouter(model_name, prompt)
        
        except Exception as e:
            print(f"Error generating outline with {model_name}: {e}")
            # Fallback to offline mode
            return self._generate_offline_outline(topic)
    
    def generate_slide_content(self, overall_topic, slide_title, model_name='gemini', online_mode=True):
        """Generate content for a specific slide"""
        if not online_mode:
            return self._generate_offline_slide(slide_title)
        
        try:
            prompt = get_slide_content_prompt(overall_topic, slide_title)
            
            if model_name == 'gemini':
                return self._call_gemini(prompt)
            else:
                return self._call_openrouter(model_name, prompt)
        
        except Exception as e:
            print(f"Error generating slide content with {model_name}: {e}")
            # Fallback to offline mode
            return self._generate_offline_slide(slide_title)
    
    def _call_gemini(self, prompt):
        """Make API call to Gemini"""
        try:
            model = genai.GenerativeModel('gemini-pro')
            response = model.generate_content(prompt)
            
            # Try to parse JSON response
            text = response.text.strip()
            if text.startswith('```json'):
                text = text[7:]
            if text.endswith('```'):
                text = text[:-3]
            
            return json.loads(text.strip())
        
        except json.JSONDecodeError:
            # If JSON parsing fails, create a structured response
            return self._create_fallback_response(response.text, "gemini")
        except Exception as e:
            print(f"Gemini API error: {e}")
            raise
    
    def _call_openrouter(self, model_name, prompt):
        """Make API call to OpenRouter (DeepSeek models)"""
        try:
            config = get_model_config(model_name)
            client = self.clients[model_name]
            
            response = client.chat.completions.create(
                model=config['model_id'],
                messages=[
                    {"role": "user", "content": prompt}
                ],
                max_tokens=config['max_tokens'],
                temperature=config['temperature']
            )
            
            text = response.choices[0].message.content.strip()
            
            # Try to parse JSON response
            if text.startswith('```json'):
                text = text[7:]
            if text.endswith('```'):
                text = text[:-3]
            
            return json.loads(text.strip())
        
        except json.JSONDecodeError:
            # If JSON parsing fails, create a structured response
            return self._create_fallback_response(text, model_name)
        except Exception as e:
            print(f"OpenRouter API error for {model_name}: {e}")
            raise
    
    def _create_fallback_response(self, text, model_name):
        """Create a structured response when JSON parsing fails"""
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        # Try to extract title and content
        title = lines[0] if lines else "Generated Content"
        content = lines[1:] if len(lines) > 1 else ["AI-generated content"]
        
        return {
            "title": title,
            "content": content[:5],  # Limit to 5 points
            "image_concept": f"Relevant illustration for {title}",
            "generated_by": model_name
        }
    
    def _generate_offline_outline(self, topic):
        """Generate a basic offline outline"""
        return {
            "title": f"Presentation: {topic}",
            "slides": [
                {
                    "type": "introduction",
                    "title": "Introduction",
                    "content": [f"Overview of {topic}", "Key objectives", "Presentation agenda"]
                },
                {
                    "type": "main", 
                    "title": "Overview",
                    "content": [f"Main aspects of {topic}", "Important considerations", "Current landscape"]
                },
                {
                    "type": "main",
                    "title": "Main Points", 
                    "content": [f"Key concepts in {topic}", "Practical applications", "Benefits and advantages"]
                },
                {
                    "type": "conclusion",
                    "title": "Conclusion",
                    "content": ["Summary of key points", "Next steps", "Questions and discussion"]
                }
            ],
            "generated_mode": "offline"
        }
    
    def _generate_offline_slide(self, slide_title):
        """Generate basic offline slide content"""
        # Determine slide type based on title keywords
        title_lower = slide_title.lower()
        
        if any(word in title_lower for word in ['intro', 'introduction', 'welcome']):
            template = get_offline_template("introduction")
        elif any(word in title_lower for word in ['overview', 'agenda', 'outline']):
            template = get_offline_template("overview")
        elif any(word in title_lower for word in ['conclusion', 'summary', 'end']):
            template = get_offline_template("conclusion")
        else:
            template = get_offline_template("main_points")
        
        # Customize the template with the actual slide title
        template["title"] = slide_title
        template["generated_mode"] = "offline"
        
        return template

# Global AI service instance
ai_service = AIService()