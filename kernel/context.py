class RollingMemory:
    def __init__(self, max_chars=12000, max_messages=40):
        self.max_chars = max_chars
        self.max_messages = max_messages
        self._messages = []

    def add(self, role, content):
        self._messages.append({"role": role, "content": content})
        self._trim()

    def clear(self):
        self._messages = []

    def messages(self):
        return list(self._messages)

    def _trim(self):
        while self._exceeds_limits():
            if not self._messages:
                break
            self._messages.pop(0)

    def _exceeds_limits(self):
        if self.max_messages and len(self._messages) > self.max_messages:
            return True
        if self.max_chars and self._total_chars() > self.max_chars:
            return True
        return False

    def _total_chars(self):
        total = 0
        for message in self._messages:
            content = message.get("content", "")
            if isinstance(content, str):
                total += len(content)
            else:
                total += len(str(content))
        return total
