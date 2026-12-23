from datetime import UTC, datetime, timedelta
from uuid import UUID
from pwdlib import PasswordHash
import jwt

from ...config import settings


password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, encoded_password: str) -> bool:
    return password_hash.verify(password, hash=encoded_password)

def create_access_token(id: UUID) -> str:
    now = datetime.now(UTC)
    to_encode = {"sub": str(id),
                 "exp": now + timedelta(seconds=settings.jwt_access_ttl),
                 "iat": now,
                 "type": "access",
                 }

    return jwt.encode(to_encode, settings.jwt_secret, algorithm=settings.jwt_algorithm)

def decode_token(token: str) -> dict | None:
    try:
        return jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
    except jwt.PyJWTError:
        return None
