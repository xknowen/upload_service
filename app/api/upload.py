from fastapi import APIRouter, UploadFile, File, Header, Request, HTTPException, status
from app.services.storage import save_upload_file
from typing import Optional
from app.core.config import settings
from app.utils.rate_limit import rate_limit
from app.schemas.upload import UploadResponse

router = APIRouter()


@router.post(
    "/",
    response_model=UploadResponse,
    tags=["upload"],
    summary="Загрузить изображение пользователя",
)
async def upload_image(
    request: Request,
    file: UploadFile = File(...),
    x_user_id: Optional[str] = Header(default=None, alias="X-User-Id"),
):
    key = x_user_id or request.client.host
    await rate_limit(request, key=key)

    if settings.require_auth and not x_user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Не передан идентификатор пользователя.",
        )

    file_path = await save_upload_file(file, user_id=x_user_id)
    return UploadResponse(path=file_path, user_id=x_user_id)
