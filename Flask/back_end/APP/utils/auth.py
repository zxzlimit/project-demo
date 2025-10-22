# 权限与身份相关的装饰器，依赖 jwt.generate/verify
from flask import request
from .jwt import verify_token
from ..common.result import Result


def require_token(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if token and token.startswith('Bearer '):
            token = token[7:]
        data = verify_token(token)
        if not data:
            return Result.unauthorized('Token无效或已过期').to_response()
        kwargs['current_user_id'] = data['user_id']
        kwargs['current_user_role'] = data['role']
        return func(*args, **kwargs)
    return wrapper


def require_role(*roles):
    from functools import wraps
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            token = request.headers.get('Authorization')
            if token and token.startswith('Bearer '):
                token = token[7:]
            data = verify_token(token)
            if not data:
                return Result.unauthorized('Token无效或已过期').to_response()
            if data['role'] not in roles:
                return Result.forbidden('权限不足，需要角色: ' + ', '.join(roles)).to_response()
            kwargs['current_user_id'] = data['user_id']
            kwargs['current_user_role'] = data['role']
            return func(*args, **kwargs)
        return wrapper
    return decorator

__all__ = ['require_token', 'require_role']
