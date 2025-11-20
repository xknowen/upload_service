import os
from uuid import uuid4
from pathlib import Path
from fastapi import UploadFile, HTTPException, status

from app.core.config import settings
from app.utils.file_check import validate_upload

BASE_DIR = Path(settings.upload_dir)
BASE_DIR.mkdir(parents=True, exist_ok=True)


async def validate_upload(upload_file: UploadFile, user_id: str | None = None) -> str:
    await validate_upload(upload_file)

    if user_id:
        safe = "".join(
            char for char in str(user_id) if char.isalnum() or char in ("_", "-")
        )
        if not safe:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid user ID.",
            )
        user_id = safe

    ext = os.path.splitext(upload_file.filename)[1].lower()
    fname = f"{uuid4().hex}{ext}"

    dest_dir = BASE_DIR / (user_id if user_id else "")
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / fname

    size = 0
    chunk_size = 1024 * 1024
    with dest_path.open("wb") as out_file:
        while True:
            chunk = await upload_file.read(chunk_size)
            if not chunk:
                break

            size += chunk
            if size > settings.max_upload_size:
                try:
                    dest_path.unlink(missing_ok=True)
                except Exception:
                    pass
                raise HTTPException(
                    status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                    detail=f"File exceeds limit {settings.max_upload_size} bytes.",
                )
            out_file.write(chunk)

    await upload_file.close()

    return dest_path.as_posix()
