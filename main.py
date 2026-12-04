"""
TyrtamAI - ИИ помощник для садоводства и ухода за растениями
Основной модуль с графическим интерфейсом
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import json
import os
from ai_engine import TyrtamAIEngine

CONFIG_FILE = "config.json"


class TyrtamAIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌱 TyrtamAI - Умный помощник садовода")
        self.root.geometry("900x650")
        self.root.configure(bg="#1a1a2e")
        
        # Загрузка конфигурации
        self.config = self.load_config()
        
        # Инициализация AI движка
        self.ai_engine = TyrtamAIEngine(
            api_key=self.config.get("api_key", ""),
            model=self.config.get("model", "gpt-3.5-turbo")
        )
        
        self.setup_ui()
        
    def load_config(self):
        """Загрузка конфигурации из файла"""
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return {"api_key": "", "model": "gpt-3.5-turbo"}
    
    def save_config(self):
        """Сохранение конфигурации"""
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(self.config, f, indent=2, ensure_ascii=False)
    
    def setup_ui(self):
        """Создание интерфейса"""
        # Стили
        style = ttk.Style()
        style.theme_use("clam")
        
        # Заголовок
        header_frame = tk.Frame(self.root, bg="#16213e", height=60)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="🌱 TyrtamAI",
            font=("Segoe UI", 20, "bold"),
            fg="#4ecca3",
            bg="#16213e"
        )
        title_label.pack(side=tk.LEFT, padx=20, pady=10)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Умный помощник садовода и агронома",
            font=("Segoe UI", 10),
            fg="#a0a0a0",
            bg="#16213e"
        )
        subtitle_label.pack(side=tk.LEFT, padx=10, pady=10)
        
        # Кнопка настроек
        settings_btn = tk.Button(
            header_frame,
            text="⚙️ Настройки API",
            font=("Segoe UI", 9),
            fg="white",
            bg="#0f3460",
            activebackground="#1a5276",
            relief=tk.FLAT,
            padx=15,
            pady=5,
            cursor="hand2",
            command=self.open_settings
        )
        settings_btn.pack(side=tk.RIGHT, padx=20)
        
        # Основная область чата
        chat_frame = tk.Frame(self.root, bg="#1a1a2e")
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        # Область сообщений
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame,
            font=("Segoe UI", 11),
            bg="#0f0f23",
            fg="#e0e0e0",
            insertbackground="white",
            wrap=tk.WORD,
            relief=tk.FLAT,
            padx=15,
            pady=15,
            spacing1=3,
            spacing3=3
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        self.chat_display.config(state=tk.DISABLED)
        
        # Настройка тегов для форматирования
        self.chat_display.tag_configure("user", foreground="#4ecca3", font=("Segoe UI", 11, "bold"))
        self.chat_display.tag_configure("ai", foreground="#e8d5b7", font=("Segoe UI", 11))
        self.chat_display.tag_configure("system", foreground="#888888", font=("Segoe UI", 9, "italic"))
        self.chat_display.tag_configure("error", foreground="#e74c3c", font=("Segoe UI", 10))
        
        # Панель быстрых вопросов
        quick_frame = tk.Frame(self.root, bg="#1a1a2e")
        quick_frame.pack(fill=tk.X, padx=15, pady=5)
        
        quick_label = tk.Label(
            quick_frame,
            text="Быстрые вопросы:",
            font=("Segoe UI", 9),
            fg="#888888",
            bg="#1a1a2e"
        )
        quick_label.pack(side=tk.LEFT)
        
        quick_questions = [
            "🌿 Как поливать томаты?",
            "🐛 Борьба с вредителями",
            "🌡️ Подготовка к зиме",
            "🌱 Что посадить весной?",
            "💧 Система полива"
        ]
        
        for q in quick_questions:
            btn = tk.Button(
                quick_frame,
                text=q,
                font=("Segoe UI", 8),
                fg="#4ecca3",
                bg="#16213e",
                activebackground="#1a5276",
                relief=tk.FLAT,
                padx=8,
                pady=3,
                cursor="hand2",
                command=lambda question=q: self.send_quick_question(question)
            )
            btn.pack(side=tk.LEFT, padx=3)
        
        # Поле ввода
        input_frame = tk.Frame(self.root, bg="#16213e", height=60)
        input_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        input_frame.pack_propagate(False)
        
        self.input_field = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#0f0f23",
            fg="white",
            insertbackground="white",
            relief=tk.FLAT,
            bd=0
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(15, 10), pady=15)
        self.input_field.bind("<Return>", lambda e: self.send_message())
        
        send_btn = tk.Button(
            input_frame,
            text="Отправить ➤",
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg="#4ecca3",
            activebackground="#3db892",
            relief=tk.FLAT,
            padx=20,
            pady=5,
            cursor="hand2",
            command=self.send_message
        )
        send_btn.pack(side=tk.RIGHT, padx=(0, 15), pady=15)
        
        # Приветственное сообщение
        self.append_message("system", "TyrtamAI запущен! Задайте вопрос о садоводстве, растениях или сельском хозяйстве.\n")
        
        # Проверка API ключа
        if not self.config.get("api_key"):
            self.append_message("system", "⚠️ API ключ не установлен. Нажмите 'Настройки API' для настройки.\n")
    
    def open_settings(self):
        """Открытие окна настроек"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Настройки API")
        settings_window.geometry("450x300")
        settings_window.configure(bg="#1a1a2e")
        settings_window.resizable(False, False)
        
        # Заголовок
        tk.Label(
            settings_window,
            text="⚙️ Настройки API ключа",
            font=("Segoe UI", 14, "bold"),
            fg="#4ecca3",
            bg="#1a1a2e"
        ).pack(pady=20)
        
        # Поле API ключа
        tk.Label(
            settings_window,
            text="OpenAI API Key:",
            font=("Segoe UI", 10),
            fg="#e0e0e0",
            bg="#1a1a2e"
        ).pack(pady=(10, 5))
        
        api_entry = tk.Entry(
            settings_window,
            font=("Segoe UI", 10),
            bg="#0f0f23",
            fg="white",
            insertbackground="white",
            relief=tk.FLAT,
            width=50,
            show="•"
        )
        api_entry.pack(pady=5, padx=30)
        api_entry.insert(0, self.config.get("api_key", ""))
        
        # Выбор модели
        tk.Label(
            settings_window,
            text="Модель:",
            font=("Segoe UI", 10),
            fg="#e0e0e0",
            bg="#1a1a2e"
        ).pack(pady=(15, 5))
        
        model_var = tk.StringVar(value=self.config.get("model", "gpt-3.5-turbo"))
        model_combo = ttk.Combobox(
            settings_window,
            textvariable=model_var,
            values=["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo", "gpt-4o", "gpt-4o-mini"],
            state="readonly",
            width=30
        )
        model_combo.pack(pady=5)
        
        # Кнопка сохранения
        def save_settings():
            self.config["api_key"] = api_entry.get().strip()
            self.config["model"] = model_var.get()
            self.save_config()
            self.ai_engine.api_key = self.config["api_key"]
            self.ai_engine.model = self.config["model"]
            messagebox.showinfo("Успех", "Настройки сохранены!")
            settings_window.destroy()
        
        tk.Button(
            settings_window,
            text="💾 Сохранить",
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg="#4ecca3",
            activebackground="#3db892",
            relief=tk.FLAT,
            padx=30,
            pady=8,
            cursor="hand2",
            command=save_settings
        ).pack(pady=25)
        
        # Подсказка
        tk.Label(
            settings_window,
            text="Получите API ключ на platform.openai.com",
            font=("Segoe UI", 8),
            fg="#888888",
            bg="#1a1a2e"
        ).pack(pady=5)
    
    def append_message(self, role, text):
        """Добавление сообщения в чат"""
        self.chat_display.config(state=tk.NORMAL)
        
        if role == "user":
            self.chat_display.insert(tk.END, f"\n👤 Вы: ", "user")
            self.chat_display.insert(tk.END, f"{text}\n", "ai")
        elif role == "ai":
            self.chat_display.insert(tk.END, f"\n🌱 TyrtamAI: ", "user")
            self.chat_display.insert(tk.END, f"{text}\n", "ai")
        elif role == "system":
            self.chat_display.insert(tk.END, f"ℹ️ {text}\n", "system")
        elif role == "error":
            self.chat_display.insert(tk.END, f"❌ Ошибка: {text}\n", "error")
        
        self.chat_display.see(tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def send_quick_question(self, question):
        """Отправка быстрого вопроса"""
        # Убираем эмодзи из вопроса для отправки
        clean_question = question.split(" ", 1)[1] if " " in question else question
        self.input_field.delete(0, tk.END)
        self.input_field.insert(0, clean_question)
        self.send_message()
    
    def send_message(self):
        """Отправка сообщения"""
        message = self.input_field.get().strip()
        if not message:
            return
        
        if not self.config.get("api_key"):
            self.append_message("error", "API ключ не установлен! Откройте настройки.")
            return
        
        # Отображаем сообщение пользователя
        self.append_message("user", message)
        self.input_field.delete(0, tk.END)
        
        # Блокируем ввод
        self.input_field.config(state=tk.DISABLED)
        
        # Показываем индикатор загрузки
        self.append_message("system", "Думаю над ответом...")
        
        # Запускаем запрос в отдельном потоке
        thread = threading.Thread(target=self.get_ai_response, args=(message,))
        thread.daemon = True
        thread.start()
    
    def get_ai_response(self, message):
        """Получение ответа от AI (в отдельном потоке)"""
        try:
            response = self.ai_engine.ask(message)
            # Удаляем индикатор загрузки
            self.chat_display.config(state=tk.NORMAL)
            content = self.chat_display.get("1.0", tk.END)
            self.chat_display.delete("1.0", tk.END)
            # Убираем последнее "Думаю над ответом..."
            lines = content.rsplit("ℹ️ Думаю над ответом...", 1)
            self.chat_display.insert(tk.END, lines[0])
            self.chat_display.config(state=tk.DISABLED)
            
            self.append_message("ai", response)
        except Exception as e:
            # Удаляем индикатор загрузки
            self.chat_display.config(state=tk.NORMAL)
            content = self.chat_display.get("1.0", tk.END)
            self.chat_display.delete("1.0", tk.END)
            lines = content.rsplit("ℹ️ Думаю над ответом...", 1)
            self.chat_display.insert(tk.END, lines[0])
            self.chat_display.config(state=tk.DISABLED)
            
            self.append_message("error", str(e))
        finally:
            self.input_field.config(state=tk.NORMAL)
            self.input_field.focus()


def main():
    root = tk.Tk()
    app = TyrtamAIApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
