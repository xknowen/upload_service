from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
import os

class Settings(BaseSettings):
    upload_dir: str = os.getenv('UPLOAD DIR', 'uploads')
    max_upload_size: int = os.getenv('MAX_UPLOAD_SIZE')

    allowed_extensions: List[str] = os.getenv('ALLOWED_EXTENSIONS')
    allowed_mime_type: List[str] = os.getenv('ALLOWED_MIME_TYPES')

    require_auth: bool = os.getenv('UPLOAD_REQUIRE_AUTH')
    pillow_verify: bool = os.getenv('UPLOAD_PILLOW_VERIFY')

    cors_allow_origins: List[str] = os.getenv('CORS_ALLOW_ORIGINS')

    rate_limit_window_sec: int = os.getenv('RATE_LIMIT_WINDOW_SEC')
    rate_limit_max_requests: int = os.getenv('RATE_LIMIT_MAX_REQUESTS')

    log_level: str = os.getenv('LOG_LEVEL')
    log_json: bool = os.getenv('LOG_JSON')

    model_config = SettingsConfigDict(
        env_file='.env', env_file_encoding='utf-8', case_sensitive=False
    )

    def __init__(self, **data):
        super().__init__(**data)

        if isinstance(self.allowed_extensions, str):
            self.allowed_extensions = [
                val.strip() for val in self.allowed_extensions.split(',') if val.strip()
            ]

        if isinstance(self.allowed_mime_type, str):
            self.allowed_mime_type = [
                val.strip() for val in self.allowed_mime_type.split(',') if val.strip()
            ]

        if isinstance(self.cors_allow_origins , str):
            self.cors_allow_origins  = [
                val.strip() for val in self.cors_allow_origins .split(',') if val.strip()
            ]


settings = Settings()