from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()


class Settings:

    def __init__(self):
        self.smart_api_key = os.getenv("SMART_API_KEY")
        self.client_code = os.getenv("CLIENT_CODE")
        self.mpin = os.getenv("MPIN")
        self.totp_secret = os.getenv("TOTP_SECRET")

        self.jwt_token = os.getenv("JWT_TOKEN")
        self.refresh_token = os.getenv("REFRESH_TOKEN")
        self.feed_token = os.getenv("FEED_TOKEN")

        self.database_url = os.getenv("DATABASE_URL")

        self.app_mode = os.getenv("APP_MODE", "paper").lower()


settings = Settings()