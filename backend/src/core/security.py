from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Any, Literal

from jose import jwt

from src.core.config import settings


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass(frozen=True)
class TokenPair:
    access_token: str
    refresh_token: str
    token_type: Literal["bearer"] = "bearer"


def _make_jwt(
    *,
    token_kind: Literal["access", "refresh"],
    subject: str,
    device_id: str,
    expires_in: int,
    extra: dict[str, Any] | None = None,
) -> str:
    now = utcnow()
    payload: dict[str, Any] = {
        "iss": settings.JWT_ISSUER,
        "sub": subject,
        "device_id": device_id,
        "iat": int(now.timestamp()),
        "exp": int((now + timedelta(seconds=expires_in)).timestamp()),
        "kind": token_kind,
    }
    if extra:
        payload.update(extra)

    secret = settings.JWT_ACCESS_SECRET if token_kind == "access" else settings.JWT_REFRESH_SECRET
    return jwt.encode(payload, secret, algorithm="HS256")


def create_access_token(subject: str, device_id: str, extra: dict[str, Any] | None = None) -> str:
    return _make_jwt(
        token_kind="access",
        subject=subject,
        device_id=device_id,
        expires_in=settings.JWT_ACCESS_TTL_SECONDS,
        extra=extra,
    )


def create_refresh_token(subject: str, device_id: str, extra: dict[str, Any] | None = None) -> str:
    return _make_jwt(
        token_kind="refresh",
        subject=subject,
        device_id=device_id,
        expires_in=settings.JWT_REFRESH_TTL_SECONDS,
        extra=extra,
    )


def decode_token(token: str, *, token_kind: Literal["access", "refresh"]) -> dict[str, Any]:
    secret = settings.JWT_ACCESS_SECRET if token_kind == "access" else settings.JWT_REFRESH_SECRET
    data = jwt.decode(token, secret, algorithms=["HS256"], options={"require": ["exp", "sub", "kind"]})
    if data.get("kind") != token_kind:
        raise ValueError("Invalid token kind")
    return data
