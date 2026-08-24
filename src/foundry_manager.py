from foundry_local_sdk import Configuration, FoundryLocalManager

from config import APP_NAME


class FoundryManager:
    _manager = None

    @classmethod
    def get_manager(cls):
        if cls._manager is None:
            config = Configuration(app_name=APP_NAME)
            FoundryLocalManager.initialize(config)
            cls._manager = FoundryLocalManager.instance

        return cls._manager