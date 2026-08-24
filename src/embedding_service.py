from config import EMBEDDING_MODEL_NAME
from src.foundry_manager import FoundryManager


class EmbeddingService:
    def __init__(
        self,
        model_name: str = EMBEDDING_MODEL_NAME,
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

        print(f"Embedding modeli hazırlanıyor: {self.model_name}")

        self.model.download()
        self.model.load()

        self.client = self.model.get_embedding_client()
        self.is_initialized = True

    def create_embedding(self, text: str) -> list[float]:
        if not text.strip():
            raise ValueError("Embedding oluşturulacak metin boş olamaz.")

        if not self.is_initialized or self.client is None:
            raise RuntimeError(
                "Embedding servisi başlatılmadı. Önce initialize() çağırılmalıdır."
            )

        response = self.client.generate_embedding(text)

        return response.data[0].embedding

    def create_embeddings_for_chunks(
        self,
        chunks: list[dict],
    ) -> list[dict]:
        embedded_chunks: list[dict] = []
        total_chunks = len(chunks)

        for index, chunk in enumerate(chunks, start=1):
            print(f"Embedding oluşturuluyor: {index}/{total_chunks}")

            embedded_chunks.append(
                {
                    **chunk,
                    "embedding": self.create_embedding(chunk["text"]),
                }
            )

        return embedded_chunks

    def close(self) -> None:
        if self.model is not None:
            self.model.unload()

        self.model = None
        self.client = None
        self.is_initialized = False