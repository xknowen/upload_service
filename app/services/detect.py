import magic
from fastapi import UploadFile
from PIL import Image
from io import BytesIO

MAGIC_MIME = magic.Magic(mime=True)

async def sniff_mime(upload_file: UploadFile) -> str:
    """
    Dececting real mime with header.
    Read first byte, then return cursor to the begining.
    """
    pos = upload_file.file.tell()
    head = await upload_file.read(4096)
    upload_file.file.seek(pos)

    detected = MAGIC_MIME.from_buffer(head)
    detected = detected.split(';')[0].strip().lower()

    return detected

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