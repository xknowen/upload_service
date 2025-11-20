from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    upload_dir: str
    max_upload_size: int

    allowed_extensions: List[str]
    allowed_mime_types: List[str]

    upload_require_auth: bool
    upload_pillow_verify: bool

    cors_allow_origins: List[str]

    rate_limit_window_sec: int
    rate_limit_max_requests: int

    log_level: str
    log_json: bool

    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8", case_sensitive=False
    )

    def __init__(self, **data):
        super().__init__(**data)

        if isinstance(self.allowed_extensions, str):
            self.allowed_extensions = [
                val.strip() for val in self.allowed_extensions.split(",") if val.strip()
            ]

        if isinstance(self.allowed_mime_type, str):
            self.allowed_mime_type = [
                val.strip() for val in self.allowed_mime_type.split(",") if val.strip()
            ]

        if isinstance(self.cors_allow_origins, str):
            self.cors_allow_origins = [
                val.strip() for val in self.cors_allow_origins.split(",") if val.strip()
            ]


settings = Settings()
