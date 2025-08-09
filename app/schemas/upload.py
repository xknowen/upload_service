from pydantic import BaseModel


class UploadResponce(BaseModel):
    path: str
    user_id: str | None = None
