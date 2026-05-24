"""
MIMO Language Tutor — AI Engine powered by MiMo V2.5
Pattern: WEBSOCKET
"""

import os
import json
import logging
import requests
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)

MIMO_API_URL = "https://api.xiaomi.com/v1/chat/completions"
MIMO_MODEL = "MiMo-V2.5"


class LanguageTutorEngine:
    """
    MIMO Language Tutor — AI Language Conversation Tutor
    Uses WEBSOCKET pattern for intelligent processing.
    """

    SYSTEM_PROMPT = '"""You are MIMO Language Tutor. Practice conversations in 20+ languages with AI playing different roles. Auto-correct grammar and suggest vocabulary. Support real-time streaming responses. Process chunks of input and stream results back incrementally."""'

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")
        self.history: List[Dict[str, Any]] = []

    def _call_mimo(self, messages: List[Dict[str, str]], temperature: float = 0.7) -> str:
        """Call MiMo V2.5 API."""
        try:
            resp = requests.post(
                MIMO_API_URL,
                json={"model": MIMO_MODEL, "messages": messages, "temperature": temperature, "max_tokens": 2048},
                headers={"Authorization": "Bearer " + self.api_key},
                timeout=60,
            )
            resp.raise_for_status()
            return resp.json()["choices"][0]["message"]["content"]
        except Exception as e:
            logger.error("MiMo API error: " + str(e))
            return "Error processing request: " + str(e)

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """Main processing pipeline."""
        user_input = input_data.get("input", "")
        if not user_input.strip():
            return {"status": "error", "message": "Input cannot be empty"}

        messages = [
            {"role": "system", "content": self.SYSTEM_PROMPT},
            {"role": "user", "content": user_input},
        ]

        answer = self._call_mimo(messages)

        result = {
            "status": "success",
            "input": user_input,
            "answer": answer,
            "model": MIMO_MODEL,
            "pattern": "websocket",
        }
        self.history.append(result)
        return result

    def get_history(self) -> List[Dict[str, Any]]:
        return self.history
