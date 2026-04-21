# ═══════════════════════════════════════════════════════════════
# FOMS - أمان كلمات المرور
# Password Security
# ═══════════════════════════════════════════════════════════════

from passlib.context import CryptContext


# ═══════════════════════════════════════════════════════════════
# سياق التشفير
# Cryptography Context
# ═══════════════════════════════════════════════════════════════

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ═══════════════════════════════════════════════════════════════
# دوال الأمان
# Security Functions
# ═══════════════════════════════════════════════════════════════

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """التحقق من كلمة المرور
    Verify password against hash"""
    import bcrypt
    password_bytes = plain_password.encode('utf-8')
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(password_bytes, hashed_bytes)


def get_password_hash(password: str) -> str:
    """تشفير كلمة المرور
    Hash password"""
    import bcrypt
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password_bytes, salt).decode('utf-8')