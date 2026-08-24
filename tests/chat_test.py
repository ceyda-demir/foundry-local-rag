from src.chat_service import ChatService


def main() -> None:
    chat_service = ChatService()

    try:
        chat_service.initialize()

        answer = chat_service.generate_answer(
            "Yapay zekâyı tek cümleyle açıkla."
        )

        print("\nModel cevabı:")
        print(answer)

    finally:
        chat_service.close()


if __name__ == "__main__":
    main()