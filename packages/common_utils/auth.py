"""Unwired JWT and password placeholder helpers.

No service, package, test, or script imports this module. These helpers are
retained for a possible future user-auth design and are not part of the current
API-key-only security boundary (D-03).

The optional `python-jose` and `passlib[bcrypt]` dependencies are intentionally
not declared because nothing imports this module. Importing the module does not
authenticate users; token helpers fail closed with RuntimeError when
JWT_SECRET_KEY is missing or blank.
"""
from __future__ import annotations

import os
from datetime import datetime, timedelta, timezone


def _secret() -> str:
    secret = os.getenv("JWT_SECRET_KEY", "").strip()
    if not secret:
        raise RuntimeError(
            "JWT_SECRET_KEY is not configured; refusing to start with an "
            "implicit secret."
        )
    return secret


ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24


def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    from jose import jwt  # imported lazily: optional dependency

    to_encode = dict(data)
    expire = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode["exp"] = expire
    return jwt.encode(to_encode, _secret(), algorithm=ALGORITHM)


def decode_access_token(token: str) -> dict | None:
    from jose import JWTError, jwt  # imported lazily: optional dependency

    try:
        return jwt.decode(token, _secret(), algorithms=[ALGORITHM])
    except JWTError:
        return None


def get_password_hash(password: str) -> str:
    from passlib.context import CryptContext

    return CryptContext(schemes=["bcrypt"], deprecated="auto").hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    from passlib.context import CryptContext

    return CryptContext(schemes=["bcrypt"], deprecated="auto").verify(
        plain_password, hashed_password
    )
