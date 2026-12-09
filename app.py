import tkinter as tk
from tkinter import scrolledtext
import threading
import requests

API_KEY = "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"
API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODELS_URL = "https://api.groq.com/openai/v1/models"
MODEL_NAME = "openai/gpt-oss-120b"

SYSTEM_PROMPT = (
    "Ты — TyrtamAI, профессиональный агроном и специалист по садоводству и сельскому хозяйству. "
    "Давай точные, практические и пошаговые рекомендации по уходу за растениями, составу почвы, "
    "графику полива, подкормкам, севообороту и защите урожая от болезней и вредителей. "
    "Отвечай на русском языке."
)


class TyrtamAIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("TyrtamAI — Агрономический ИИ-ассистент")
        self.root.geometry("760x580")
        self.root.configure(bg="#1e2923")

        self.current_model = MODEL_NAME
        self.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        self._build_ui()

    def _build_ui(self):
        top_frame = tk.Frame(self.root, bg="#26352d", pady=8, padx=10)
        top_frame.pack(fill=tk.X)

        tk.Label(
            top_frame,
            text="Статус: Подключено к ядру TyrtamAI",
            bg="#26352d",
            fg="#d8f3dc",
            font=("Segoe UI", 10, "bold"),
        ).pack(side=tk.LEFT)

        self.model_label = tk.Label(
            top_frame,
            text=f"Модель: {self.current_model}",
            bg="#26352d",
            fg="#95d5b2",
            font=("Segoe UI", 9),
        )
        self.model_label.pack(side=tk.RIGHT)

        self.chat_display = scrolledtext.ScrolledText(
            self.root,
            wrap=tk.WORD,
            state=tk.DISABLED,
            bg="#f4f8f5",
            fg="#1b2620",
            font=("Segoe UI", 10),
            padx=12,
            pady=12,
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.chat_display.tag_config("user", foreground="#1b4332", font=("Segoe UI", 10, "bold"))
        self.chat_display.tag_config("ai", foreground="#2d6a4f", font=("Segoe UI", 10, "bold"))

        bottom_frame = tk.Frame(self.root, bg="#1e2923", pady=8, padx=10)
        bottom_frame.pack(fill=tk.X)

        self.input_field = tk.Entry(bottom_frame, font=("Segoe UI", 11))
        self.input_field.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.input_field.bind("<Return>", lambda event: self.send_message())

        self.send_btn = tk.Button(
            bottom_frame,
            text="Отправить",
            command=self.send_message,
            bg="#40916c",
            fg="white",
            font=("Segoe UI", 10, "bold"),
            padx=16,
            pady=4,
            relief=tk.FLAT,
        )
        self.send_btn.pack(side=tk.RIGHT)

        self._append_text(
            "TyrtamAI",
            "Система готова к работе. Задайте вопрос о растениях, почве или удобрениях.\n\n",
            "ai",
        )

    def _append_text(self, sender, text, tag):
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"{sender}: ", tag)
        self.chat_display.insert(tk.END, f"{text}\n")
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)

    def send_message(self):
        user_text = self.input_field.get().strip()
        if not user_text:
            return

        self.input_field.delete(0, tk.END)
        self._append_text("Вы", user_text, "user")
        self.messages.append({"role": "user", "content": user_text})
        self.send_btn.configure(state=tk.DISABLED, text="Думаю...")

        thread = threading.Thread(target=self._query_llm, daemon=True)
        thread.start()

    def _detect_available_model(self, headers):
        resp = requests.get(MODELS_URL, headers=headers, timeout=30)
        if not resp.ok:
            return None
        models_data = resp.json().get("data", [])
        excluded = ("whisper", "guard", "tts", "embed")
        for item in models_data:
            mid = item.get("id", "")
            if mid and all(word not in mid.lower() for word in excluded):
                return mid
        return None

    def _query_llm(self):
        headers = {
            "Authorization": f"Bearer {API_KEY.strip()}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.current_model,
            "messages": self.messages,
            "temperature": 0.4,
        }

        try:
            response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
            if response.status_code == 404:
                detected = self._detect_available_model(headers)
                if detected:
                    self.current_model = detected
                    payload["model"] = detected
                    self.root.after(0, self.model_label.configure, {"text": f"Модель: {detected}"})
                    response = requests.post(API_URL, headers=headers, json=payload, timeout=60)

            if not response.ok:
                self.root.after(0, self._handle_error, f"Код {response.status_code}: {response.text}")
                return

            data = response.json()
            reply = data["choices"][0]["message"]["content"]
            self.messages.append({"role": "assistant", "content": reply})
            self.root.after(0, self._handle_response, reply)
        except Exception as err:
            self.root.after(0, self._handle_error, str(err))

    def _handle_response(self, reply):
        self._append_text("TyrtamAI", f"{reply}\n", "ai")
        self.send_btn.configure(state=tk.NORMAL, text="Отправить")

    def _handle_error(self, error_msg):
        self._append_text("Система", f"Ошибка запроса: {error_msg}\n", "ai")
        self.send_btn.configure(state=tk.NORMAL, text="Отправить")


if __name__ == "__main__":
    root = tk.Tk()
    app = TyrtamAIApp(root)
    root.mainloop()