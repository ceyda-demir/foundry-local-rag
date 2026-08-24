from config import TOP_K, SIMILARITY_THRESHOLD
from src.chat_service import ChatService
from src.database_service import DatabaseService
from src.embedding_service import EmbeddingService
from src.prompt_builder import PromptBuilder
from src.search_engine import SearchEngine


class RAGService:
    def __init__(self, top_k: int = TOP_K) -> None:
        if top_k <= 0:
            raise ValueError("top_k sıfırdan büyük olmalıdır.")

        self.top_k = top_k

        self.embedding_service = EmbeddingService()
        self.database_service = DatabaseService()
        self.search_engine = SearchEngine()
        self.prompt_builder = PromptBuilder()
        self.chat_service = ChatService()

        self.is_initialized = False

    def initialize(self) -> None:
        if self.is_initialized:
            return

        self.database_service.create_table()

        if not self.database_service.has_chunks():
            raise RuntimeError(
                "Veritabanında belge parçası bulunamadı. "
                "Önce 'python index_documents.py' çalıştırılmalıdır."
            )

        self.embedding_service.initialize()
        self.chat_service.initialize()

        self.is_initialized = True

    def retrieve(self, question: str) -> list[dict]:
        if not question.strip():
            raise ValueError("Soru boş olamaz.")

        if not self.is_initialized:
            raise RuntimeError("RAG servisi başlatılmadı.")

        question_embedding = (
            self.embedding_service.create_embedding(question)
        )

        chunks = self.database_service.get_all_chunks()

        return self.search_engine.search(
            question_embedding=question_embedding,
            chunks=chunks,
            top_k=self.top_k,
        )

    def answer(self, question: str) -> str:
        search_results = self.retrieve(question)

        if not search_results:
            return "Bu bilgi belgede bulunmuyor."

        best_score = search_results[0]["score"]

        if best_score < SIMILARITY_THRESHOLD:
            return "Bu bilgi belgede bulunmuyor."

        user_prompt = self.prompt_builder.build_user_prompt(
            question=question,
            search_results=search_results,
        )

        answer = self.chat_service.generate_answer(
            user_prompt=user_prompt
        )

        best_source = search_results[0]

        source_info = (
            f"\n\nKaynak: {best_source['filename']} "
            f"— Chunk {best_source['chunk_index']}"
        )

        return answer + source_info

    def close(self) -> None:
        self.embedding_service.close()
        self.chat_service.close()
        self.is_initialized = False