# 登录相关路由
from flask import request
from ..models import Demo
from . import blue
from ..utils.auth import require_role  # 导入角色权限装饰器
from ..common.result import Result


@blue.route('/demo/<int:user_id>', methods=['GET'])
@require_role('user')
def get_user(user_id, current_user_id, current_user_role):
    try:
        if user_id <= 0:
            return Result.bad_request("用户ID必须大于0").to_response()
        
        user = Demo.query.get(user_id)
        
        if not user:
            return Result.not_found("用户不存在").to_response()
        
        user_data = {
            'id': user.id, 
            'name': user.name, 
            'age': user.age, 
            'role': current_user_role
        }
        
        return Result.success(user_data, "获取用户信息成功").to_response()
        
    except Exception as e:
        return Result.error(f"获取用户信息失败: {str(e)}").to_response()
