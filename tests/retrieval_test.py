from src.database_service import DatabaseService
from src.embedding_service import EmbeddingService
from src.search_engine import SearchEngine


def main():
    database_service = DatabaseService()
    embedding_service = EmbeddingService()
    search_engine = SearchEngine()

    chunks = database_service.get_all_chunks()

    if not chunks:
        raise RuntimeError(
            "Veritabanında chunk bulunamadı. Önce python main.py çalıştır."
        )

    print(f"Veritabanından {len(chunks)} chunk yüklendi.")

    try:
        embedding_service.initialize()

        question = input("\nSorunuzu yazın: ").strip()

        if not question:
            print("Soru boş bırakılamaz.")
            return

        question_embedding = embedding_service.create_embedding(question)

        results = search_engine.search(
            question_embedding=question_embedding,
            chunks=chunks,
            top_k=3,
        )

        print("\nEn alakalı parçalar:")

        for order, result in enumerate(results, start=1):
            print("\n" + "=" * 60)
            print(f"Sonuç {order}")
            print(f"Dosya: {result['filename']}")
            print(f"Chunk: {result['chunk_index']}")
            print(f"Benzerlik skoru: {result['score']:.4f}")
            print("-" * 60)
            print(result["text"])

    finally:
        embedding_service.close()


if __name__ == "__main__":
    main()