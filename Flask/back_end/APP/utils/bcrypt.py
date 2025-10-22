# 密码哈希与校验封装（bcrypt）
import bcrypt

def decode_password(raw_encrypted: str) -> str:
    """预处理前端传来的密码（当前无加密，仅做 strip）。"""
    if raw_encrypted is None:
        return ''
    return raw_encrypted.strip()

def hash_password(raw: str) -> str:
    return bcrypt.hashpw(raw.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def check_password(raw: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(raw.encode('utf-8'), hashed.encode('utf-8'))
    except Exception:
        return False

__all__ = ['hash_password', 'check_password', 'decode_password']
