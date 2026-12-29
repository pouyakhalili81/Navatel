
import json
import urllib.request
import urllib.error

from django.conf import settings


class OllamaClient:
    def __init__(self):
        self.base_url = getattr(
            settings,
            "OLLAMA_BASE_URL",
            "http://127.0.0.1:11434"
        )

        self.model = getattr(
            settings,
            "OLLAMA_MODEL",
            "qwen2.5:3b"
        )

        self.timeout = getattr(
            settings,
            "OLLAMA_TIMEOUT",
            120
        )

    def chat(self, messages, temperature=0.3):
        url = f"{self.base_url}/api/chat"

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": temperature
            }
        }

        request = urllib.request.Request(
            url,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json"
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(
                request,
                timeout=self.timeout
            ) as response:

                result = json.loads(
                    response.read().decode("utf-8")
                )

                return {
                    "success": True,
                    "answer": result.get("message", {}).get("content", ""),
                    "model": result.get("model"),
                    "total_duration": result.get("total_duration"),
                }

        except urllib.error.URLError as error:
            return {
                "success": False,
                "error": f"Ollama connection error: {error}"
            }

        except Exception as error:
            return {
                "success": False,
                "error": str(error)
            }
