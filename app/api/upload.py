from fastapi import APIRouter, UploadFile, File, Header, HTTPException, status
from app.services.storage import save_upload_file
from typing import Optional
from upload_service.app.core.config import settings

router = APIRouter()

@router.post('/', summary='Загрузить изображение пользователя')
async def upload_image(
    file: UploadFile = File(...),
    x_user_id: Optional[str] = Header(default=None, alias='X-User-Id'), 
    ):
    if settings.require_auth and not x_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Не передан идентификатор пользователя.'
        )
    
    file_path = await save_upload_file(file, user_id=x_user_id)
    return{'file_path': file_path, 'user_id': x_user_id}