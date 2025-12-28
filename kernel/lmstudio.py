import json

import requests


class LMStudioClient:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")

    def chat(self, model, messages, temperature=0.2, max_tokens=None, timeout=120):
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
        }
        if max_tokens is not None:
            payload["max_tokens"] = max_tokens

        url = f"{self.base_url}/chat/completions"
        response = requests.post(url, json=payload, timeout=timeout)
        response.raise_for_status()
        data = response.json()
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError):
            return json.dumps(data, ensure_ascii=True, indent=2)
