from abc import ABC, abstractmethod
from typing import Dict, Any
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()


class BaseAgent(ABC):

    def __init__(self, name: str, role: str):

        self.name = name
        self.role = role

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        self.client = Groq(api_key=api_key)

    async def call_llm(self, prompt: str):

        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    def log(self, message: str):
        print(f"[{self.name}] {message}")

    @abstractmethod
    async def execute(self, task: str, context: Dict[str, Any] = None):
        pass