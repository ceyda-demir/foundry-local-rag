from src.rag_service import RAGService


def main() -> None:
    rag_service = RAGService()

    try:
        print("RAG sistemi başlatılıyor...")
        rag_service.initialize()

        print("\nSistem hazır.")
        print("Çıkmak için 'çıkış' yazın.")

        while True:
            question = input("\nSorunuz: ").strip()

            if question.lower() in {
                "çıkış",
                "cikis",
                "exit",
                "quit",
            }:
                print("Program kapatılıyor.")
                break

            if not question:
                print("Lütfen bir soru yazın.")
                continue

            try:
                answer = rag_service.answer(question)

                print("\nCevap:")
                print(answer)

            except Exception as error:
                print(f"\nSoru cevaplanırken hata oluştu: {error}")

    except Exception as error:
        print(f"\nSistem başlatılamadı: {error}")

    finally:
        rag_service.close()


if __name__ == "__main__":
    main()