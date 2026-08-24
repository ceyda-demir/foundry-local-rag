from foundry_local_sdk import Configuration, FoundryLocalManager


MODEL_NAME = "qwen3-embedding-0.6b"


def main():
    print("Foundry Local başlatılıyor...")

    config = Configuration(app_name="FoundryRAG")
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance

    print(f"Embedding modeli hazırlanıyor: {MODEL_NAME}")

    model = manager.catalog.get_model(MODEL_NAME)

    model.download(
        lambda progress: print(
            f"\rModel indiriliyor: %{progress:.1f}",
            end="",
            flush=True,
        )
    )

    print("\nModel yükleniyor...")
    model.load()

    client = model.get_embedding_client()

    test_text = "Yapay zekanın amacı makineleri daha akıllı hale getirmektir."

    response = client.generate_embedding(test_text)
    embedding = response.data[0].embedding

    print("\nEmbedding başarıyla oluşturuldu.")
    print("Vektör boyutu:", len(embedding))
    print("İlk 10 değer:")
    print(embedding[:10])

    model.unload()
    print("\nModel kapatıldı.")


if __name__ == "__main__":
    main()