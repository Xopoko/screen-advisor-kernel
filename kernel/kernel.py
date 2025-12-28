from .context import RollingMemory
from .lmstudio import LMStudioClient
from .messages import system_message, user_message, vision_user_message


class Kernel:
    def __init__(
        self,
        base_url,
        model,
        system_prompt,
        max_history_chars=12000,
        max_history_messages=40,
    ):
        self.client = LMStudioClient(base_url)
        self.model = model
        self.system_prompt = system_prompt
        self.memory = RollingMemory(
            max_chars=max_history_chars, max_messages=max_history_messages
        )

    def clear(self):
        self.memory.clear()

    def build_messages(self, extra_messages=None):
        messages = [system_message(self.system_prompt)]
        messages.extend(self.memory.messages())
        if extra_messages:
            messages.extend(extra_messages)
        return messages

    def ask_text(self, text, temperature=0.2, max_tokens=None, timeout=120):
        pending = user_message(text)
        messages = self.build_messages([pending])
        response = self.client.chat(
            self.model,
            messages,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )
        self.memory.add("user", text)
        self.memory.add("assistant", response)
        return response

    def ask_with_image(
        self,
        prompt,
        image_b64,
        temperature=0.2,
        max_tokens=None,
        timeout=120,
        remember_prompt=True,
    ):
        pending = vision_user_message(prompt, image_b64)
        messages = self.build_messages([pending])
        response = self.client.chat(
            self.model,
            messages,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=timeout,
        )
        if remember_prompt:
            self.memory.add("user", prompt)
        self.memory.add("assistant", response)
        return response
