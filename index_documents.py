from src.pdf_reader import PDFReader
from src.chunker import TextChunker
from src.embedding_service import EmbeddingService
from src.database_service import DatabaseService


def main():
    print("PDF dosyaları okunuyor...")

    pdf_reader = PDFReader()
    documents = pdf_reader.read_all_pdfs()

    print(f"Okunan PDF sayısı: {len(documents)}")

    chunker = TextChunker(
        chunk_size=500,
        chunk_overlap=100,
    )

    chunks = chunker.split_documents(documents)

    print(f"Oluşturulan chunk sayısı: {len(chunks)}")

    embedding_service = EmbeddingService()
    database_service = DatabaseService()

    try:
        embedding_service.initialize()

        embedded_chunks = (
            embedding_service.create_embeddings_for_chunks(chunks)
        )

        database_service.create_table()
        database_service.clear_chunks()
        database_service.insert_chunks(embedded_chunks)

        saved_count = database_service.count_chunks()

        print("\nİşlem tamamlandı.")
        print(f"Veritabanına kaydedilen chunk sayısı: {saved_count}")
        print("Veritabanı: database/rag.db")

    finally:
        embedding_service.close()


if __name__ == "__main__":
    main()