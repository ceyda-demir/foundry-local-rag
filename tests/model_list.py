from src.foundry_manager import FoundryManager


def main():
    print("Foundry Local model kataloğu okunuyor...\n")

    manager = FoundryManager.get_manager()
    models = manager.catalog.list_models()

    for model in models:
        print("----- MODEL -----")

        for attr in [
            "alias",
            "name",
            "id",
            "model_id",
            "task",
            "provider",
        ]:
            if hasattr(model, attr):
                print(f"{attr}: {getattr(model, attr)}")

        print()


if __name__ == "__main__":
    main()