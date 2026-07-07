import requests

from config import (
    OLLAMA_BASE_URL,
    OLLAMA_MODEL
)

from modules.session_manager import SessionManager


class LLM:

    def __init__(self):

        self.session_manager = SessionManager()

        self.system_prompt = (
            "You are a professional AI voice assistant. "
            "Remember the conversation only within the current session. "
            "Be polite, concise and conversational. "
            "Do not use emojis."
        )

    def generate(
            self,
            session_id,
            user_message
    ):

        # ----------------------------------------
        # Save User Message
        # ----------------------------------------

        self.session_manager.save_message(
            session_id,
            "user",
            user_message
        )

        conversation = self.session_manager.load_conversation(
            session_id
        )

        # ----------------------------------------
        # Build Prompt
        # ----------------------------------------

        prompt = self.system_prompt + "\n\n"

        for message in conversation["messages"]:

            if message["role"] == "user":

                prompt += f"User: {message['content']}\n"

            else:

                prompt += f"Assistant: {message['content']}\n"

        prompt += "Assistant:"

        # ----------------------------------------
        # Ask Ollama
        # ----------------------------------------

        response = requests.post(

            f"{OLLAMA_BASE_URL}/api/generate",

            json={

                "model": OLLAMA_MODEL,

                "prompt": prompt,

                "stream": False,

                "options": {

                    "temperature": 0.2,

                    "num_predict": 80

                }

            },

            timeout=120

        )

        response.raise_for_status()

        assistant_reply = response.json()["response"].strip()

        # ----------------------------------------
        # Save Assistant Reply
        # ----------------------------------------

        self.session_manager.save_message(

            session_id,

            "assistant",

            assistant_reply

        )

        return assistant_reply