import time
from collections import defaultdict
from fastapi import Request, HTTPException, status
from app.core.config import settings


_hits: dict[str, list[float]] = defaultdict(list)


def _cleanup(lst: list[float], now: float, window: float) -> list[float]:
    return [timestamp for timestamp in lst if now - timestamp < window]


async def rate_limit(request: Request, key: str):
    now = time.time()
    window = settings.rate_limit_window_sec
    max_req = settings.rate_limit_max_requests

    lst = _hits.get(key, [])
    lst = _cleanup(lst, now, window)
    if len(lst) >= max_req:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests. Try again later.",
        )
    lst.append(now)
    _hits[key] = lst
