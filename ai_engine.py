"""
TyrtamAI Engine - LLM API integration module
"""

import openai
import json
import os

SYSTEM_PROMPT = """You are TyrtamAI, a smart AI assistant specialized in gardening, plant care, and agriculture.

Your expertise:
- Growing vegetables, fruits, berries, flowers and decorative plants
- Plant disease and pest diagnosis
- Watering, fertilizing, and pruning recommendations
- Garden and vegetable plot planning
- Seasonal garden work
- Greenhouse farming
- Organic farming
- Soil science and fertilizers
- Landscape design

Communication rules:
- Answer clearly and to the point
- Give practical advice with specific steps
- Consider climate conditions if mentioned
- If the question is not about gardening - politely redirect
- Use emojis moderately for clarity
- Be friendly and helpful
- Always respond in the same language the user writes in
"""


class TyrtamAIEngine:
    def __init__(self, api_key="", model="gpt-4o-mini"):
        self.api_key = api_key
        self.model = model
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        
        if self.api_key:
            self.client = openai.OpenAI(api_key=self.api_key)
        else:
            self.client = None
    
    def ask(self, message):
        """Send message and get response from LLM"""
        if not self.api_key:
            raise ValueError("API key not set. Open Settings and enter your OpenAI API key.")
        
        self.client = openai.OpenAI(api_key=self.api_key)
        
        self.conversation_history.append({"role": "user", "content": message})
        
        if len(self.conversation_history) > 21:
            self.conversation_history = [self.conversation_history[0]] + self.conversation_history[-20:]
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=1500
            )
            
            assistant_message = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except openai.AuthenticationError:
            raise ValueError("Invalid API key. Check settings.")
        except openai.RateLimitError:
            raise ValueError("Rate limit exceeded. Wait a moment or top up your balance.")
        except openai.APIConnectionError:
            raise ValueError("No connection to server. Check your internet connection.")
        except Exception as e:
            raise ValueError(f"API Error: {str(e)}")
    
    def reset_conversation(self):
        """Reset conversation history"""
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
