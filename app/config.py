import os

class Settings:
    def __init__(self):
        self.env = os.getenv("APP_ENV")
        self.debug = os.getenv("DEBUG_MODE")
        self.secret_key = os.getenv("SECRET_KEY")

        if self.env is None:
            raise RuntimeError("APP_ENV is not set")

        if self.secret_key is None:
            raise RuntimeError("SECRET_KEY is not set")

settings = Settings()