from config import CHAT_MODEL_NAME
from src.foundry_manager import FoundryManager
from src.prompt_builder import PromptBuilder


class ChatService:
    def __init__(
        self,
        model_name: str = CHAT_MODEL_NAME,
    ) -> None:
        self.model_name = model_name

        self.model = None
        self.client = None
        self.is_initialized = False

    def initialize(self) -> None:
        if self.is_initialized:
            return

        manager = FoundryManager.get_manager()

        self.model = manager.catalog.get_model(self.model_name)

        print(f"Chat modeli hazırlanıyor: {self.model_name}")

        self.model.download()
        self.model.load()

        self.client = self.model.get_chat_client()
        self.is_initialized = True

    def generate_answer(
        self,
        user_prompt: str,
        system_prompt: str = PromptBuilder.SYSTEM_PROMPT,
    ) -> str:
        if not user_prompt.strip():
            raise ValueError("Kullanıcı prompt'u boş olamaz.")

        if not self.is_initialized or self.client is None:
            raise RuntimeError(
                "Chat servisi başlatılmadı. Önce initialize() çağırılmalıdır."
            )

        messages = [
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ]

        response = self.client.complete_chat(messages)

        if not response.choices:
            raise RuntimeError("Chat modeli herhangi bir cevap üretmedi.")

        answer = response.choices[0].message.content

        if answer is None or not answer.strip():
            raise RuntimeError("Chat modelinden boş cevap döndü.")

        return answer.strip()

    def close(self) -> None:
        if self.model is not None:
            self.model.unload()

        self.model = None
        self.client = None
        self.is_initialized = False