import os
from uuid import uuid4
from fastapi import UploadFile, HTTPException, status
from upload_service.app.core.config import settings
from pathlib import Path
from app.services.detect import sniff_mime, pillow_is_image

BASE_DIR = Path(settings.upload_dir)
BASE_DIR.mkdir(parents=True, exist_ok=True)

async def validate_upload(upload_file: UploadFile) -> None:
    detected_mime = await sniff_mime(upload_file)
    if detected_mime not in settings.allowed_mime_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'Недопустимый тип файла: {detected_mime}.',
        )
    
    ext = os.path.splitext(upload_file.filename)[1].lower()
    if ext not in settings.allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f'Недопустимое расширение: {ext}.',
        )
    
    if settings.pillow_verify:
        ok = await pillow_is_image(upload_file)
        if not ok:
            raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Файл не паспознан как корректное изображение.',
        )


async def save_upload_file(upload_file: UploadFile, user_id: str | None = None) -> str:
    await validate_upload(upload_file)
    ext = os.path.splitext(upload_file.filename)[1]
    unique_filename = f'{uuid4().hex}{ext}'

    user_id = str(user_id).strip() if user_id else None

    if user_id and ('/' in user_id or '\\' in user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Некорректный идентификатор пользователя.',
        )
    
    dest_dir = BASE_DIR / (user_id if user_id else '')
    dest_dir.mkdir(parents=True, exist_ok=True)

    dest_path = dest_dir/unique_filename

    size = 0

    chunk_size = 1024 * 1024

    with dest_path.open('wb') as out_file:
        while True:
            chunk = await upload_file.read(chunk_size)
            if not chunk:
                break

            size += len(chunk)
            if size > settings.max_upload_size:
                try:
                    dest_path.unlink(missing_ok=True)

                except Exception:
                    pass
                raise HTTPException(
                    status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
                    detail=f'Файл превышает размер{settings.max_upload_size} байт.'
                )
            
            out_file.write(chunk)

        await upload_file.close()

    return str(dest_path.as_posix())