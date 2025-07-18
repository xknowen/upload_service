from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
import os
from getenv import loa

class Settings(BaseSettings):
    upload_dir: str = os.getenv('UPLOAD DIR', 'uploads')

    max_upload_size: int = os.getenv('MAX_UPLOAD_SIZE', 10 * 1024 * 1024)

    allowed_extensions: List[str] = ['.jpg', '.jpeg', '.png', '.webp']

    allowed_mime_type: List[str] = [
        'image/jpeg',
        'image/png',
        'image/webp',
    ]

    require_auth: bool = os.getenv('UPLOAD_REQUIRE_AUTH', 'true').lower() == 'true'

    pillow_verify: bool = os.getenv('UPLOAD_PILLOW_VERIFY', 'false').lower() == 'true'


settings = Settings()