"""
TyrtamAI Engine - Модуль работы с LLM API
"""

import openai
import json
import os

SYSTEM_PROMPT = """Ты — TyrtamAI, умный ИИ-помощник для садоводства, ухода за растениями и сельского хозяйства.

Твои expertise:
- Выращивание овощей, фруктов, ягод, цветов и декоративных растений
- Диагностика болезней растений и вредителей
- Рекомендации по поливу, подкормке, обрезке
- Планирование огорода и сада
- Сезонные работы в саду и на огороде
- Тепличное хозяйство
- Органическое земледелие
- Почвоведение и удобрения
- Ландшафтный дизайн

Правила общения:
- Отвечай понятно и по делу
- Давай практические советы с конкретными шагами
- Учитывай климатические условия если они указаны
- Если вопрос не связан с садоводством — вежливо переадресуй
- Используй эмодзи умеренно для наглядности 🌱
- Будь дружелюбным и полезным
"""


class TyrtamAIEngine:
    def __init__(self, api_key="", model="gpt-3.5-turbo"):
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
        """Отправка сообщения и получение ответа от LLM"""
        if not self.api_key:
            raise ValueError("API ключ не установлен. Откройте настройки и введите ключ OpenAI API.")
        
        # Инициализация клиента с текущим ключом
        self.client = openai.OpenAI(api_key=self.api_key)
        
        # Добавляем сообщение пользователя в историю
        self.conversation_history.append({"role": "user", "content": message})
        
        # Ограничиваем историю (последние 20 сообщений + system prompt)
        if len(self.conversation_history) > 21:
            self.conversation_history = [self.conversation_history[0]] + self.conversation_history[-20:]
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=1000
            )
            
            assistant_message = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except openai.AuthenticationError:
            raise ValueError("Неверный API ключ. Проверьте настройки.")
        except openai.RateLimitError:
            raise ValueError("Превышен лимит запросов. Подождите немного или пополните баланс.")
        except openai.APIConnectionError:
            raise ValueError("Нет подключения к серверу. Проверьте интернет-соединение.")
        except Exception as e:
            raise ValueError(f"Ошибка API: {str(e)}")
    
    def reset_conversation(self):
        """Сброс истории разговора"""
        self.conversation_history = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
