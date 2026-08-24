import math

from config import TOP_K


class SearchEngine:
    @staticmethod
    def cosine_similarity(
        vector1: list[float],
        vector2: list[float],
    ) -> float:
        if len(vector1) != len(vector2):
            raise ValueError("Vektör boyutları eşit olmalıdır.")

        dot_product = sum(
            value1 * value2
            for value1, value2 in zip(vector1, vector2)
        )

        norm1 = math.sqrt(sum(value * value for value in vector1))
        norm2 = math.sqrt(sum(value * value for value in vector2))

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return dot_product / (norm1 * norm2)

    def search(
        self,
        question_embedding: list[float],
        chunks: list[dict],
        top_k: int = TOP_K,
    ) -> list[dict]:
        if top_k <= 0:
            raise ValueError("top_k sıfırdan büyük olmalıdır.")

        scored_chunks = []

        for chunk in chunks:
            score = self.cosine_similarity(
                question_embedding,
                chunk["embedding"],
            )

            scored_chunks.append(
                {
                    **chunk,
                    "score": score,
                }
            )

        scored_chunks.sort(
            key=lambda item: item["score"],
            reverse=True,
        )

        return scored_chunks[:top_k]