import openai

class AI:
    def __init__(self, api_key: str, base_url: str = None, model: str = "gpt-3.5-turbo"):
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.messages = []
        self._client = openai.OpenAI(api_key=api_key, base_url=base_url) if base_url else openai.OpenAI(api_key=api_key)

    def add_message(self, role: str, content: str):
        self.messages.append({"role": role, "content": content})

    def chat(self, content: str, role: str = "user", **kwargs):
        self.add_message(role, content)
        response = self._client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            **kwargs
        )
        reply = response.choices[0].message.content
        self.add_message("assistant", reply)
        return reply

    def get_messages(self):
        return self.messages

def DSAI():
    return AI()