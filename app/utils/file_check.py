import os
from io import BytesIO
from PIL import Image
from fastapi import HTTPException, status
from fastapi import UploadFile
from app.core.config import settings

try:
    import magic

    MAGIC_MIME = magic.Magic(mime=True)

except Exception:
    MAGIC_MIME = None


async def detect_mime(upload_file: UploadFile) -> str:
    if not MAGIC_MIME:
        return (
            upload_file.content_type.lower()
            if upload_file.content_type
            else "application/octet-stream"
        )

    pos = upload_file.file.tell()
    head = await upload_file.read(8192)
    upload_file.file.seek(pos)
    detected = MAGIC_MIME.from_buffer(head)
    return detected.split(";")[0].strip().lower()


async def pillow_is_image(upload_file: UploadFile) -> bool:
    pos = upload_file.file.tell()
    data = await upload_file.read(65536)
    upload_file.file.seek(pos)

    try:
        with Image.open(BytesIO(data)) as img:
            img.verify()
            return True
    except Exception:
        return False


async def validate_upload(upload_file: UploadFile):
    detected_mime = await detect_mime(upload_file)
    if detected_mime not in settings.allowed_mime_type:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file type:{detected_mime}.",
        )

    extension = os.path.splitext(upload_file.filename)[1].lower()
    if extension not in settings.allowed_extensions:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid file extension:{extension}.",
        )

    if settings.pillow_verify:
        if not await pillow_is_image(upload_file):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The file is not recognized as a valid image.",
            )
