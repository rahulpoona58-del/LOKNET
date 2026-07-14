import datetime
import hmac
import hashlib
import struct
import time
import base64
import jwt
from passlib.context import CryptContext
from .config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.datetime.utcnow() + datetime.timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire, "type": "access"})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.datetime.utcnow() + datetime.timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire, "type": "refresh"})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)

# Standard compliant RFC 6238 TOTP validation
def get_hotp_token(secret: str, intervals_no: int) -> int:
    key = base64.b32decode(secret, casefold=True)
    msg = struct.pack(">Q", intervals_no)
    h = hmac.new(key, msg, hashlib.sha1).digest()
    o = h[19] & 15
    h_int = (struct.unpack(">I", h[o:o+4])[0] & 0x7fffffff)
    return h_int % 1000000

def verify_totp(secret: str, token: str) -> bool:
    try:
        token_val = int(token)
    except ValueError:
        return False
    current_time = int(time.time()) // 30
    for offset in [-1, 0, 1]:
        if get_hotp_token(secret, current_time + offset) == token_val:
            return True
    return False

def generate_totp_secret() -> str:
    # Return a base32 encoded 16-character string
    import random
    import string
    chars = string.ascii_uppercase + "234567"
    return "".join(random.choice(chars) for _ in range(16))
