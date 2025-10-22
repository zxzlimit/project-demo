# 仅保留 JWT 生成与验证功能
from flask import current_app
import datetime
import importlib
from ..models import Users  # 替换 Login 为 Users

pyjwt = importlib.import_module('jwt')
TOKEN_EXPIRE_DAYS = 7


def generate_token(user_id: int) -> str:
    secret_key = current_app.config.get('SECRET_KEY', 'CHANGE_ME')
    user = Users.query.get(user_id)  # 修改查询模型
    role = user.role if user else 'user'
    payload = {
        'user_id': user_id,
        'role': role,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(days=TOKEN_EXPIRE_DAYS),
        'iat': datetime.datetime.utcnow()
    }
    token = pyjwt.encode(payload, secret_key, algorithm='HS256')
    ttl = TOKEN_EXPIRE_DAYS * 24 * 3600
    # 保存：按 token 查用户 + 按用户查 token（便于复用）
    current_app.redis.setex(f'token:{token}', ttl, user_id)
    current_app.redis.setex(f'user_token:{user_id}', ttl, token)
    return token


def verify_token(token: str):
    if not token:
        return None
    user_id = current_app.redis.get(f'token:{token}')
    if not user_id:
        return None
    secret_key = current_app.config.get('SECRET_KEY', 'CHANGE_ME')
    try:
        payload = pyjwt.decode(token, secret_key, algorithms=['HS256'])
        return {'user_id': int(payload.get('user_id')), 'role': payload.get('role')}
    except Exception:
        return None


def get_or_create_token(user_id: int) -> str:
    # 先尝试获取该用户现有 token
    existing = current_app.redis.get(f'user_token:{user_id}')
    if existing:
        data = verify_token(existing)
        if data and data.get('user_id') == user_id:
            return existing  # 未过期则复用
    # 不存在或失效则生成新 token
    return generate_token(user_id)

__all__ = ['generate_token', 'verify_token', 'get_or_create_token']
