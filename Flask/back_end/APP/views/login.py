# 登录与用户管理路由
from flask import request
from ..models import Users  
from . import blue
from ..utils.jwt import get_or_create_token
from ..utils.auth import require_token, require_role
from ..utils.bcrypt import hash_password, check_password, decode_password  
from ..db.exts import db
from ..common.result import Result

# 注册接口：创建新用户（强制角色为 user），返回初始 token
@blue.route('/users/register', methods=['POST'])
def register():
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    raw_pwd = decode_password(data.get('password'))  # 解密/清洗
    role = 'user'
    if not username or not raw_pwd:
        return Result.bad_request('缺少用户名或密码').to_response()
    if Users.query.filter_by(username=username).first():  # 修改查询模型
        return Result.error_with_code('409', '用户名已存在').to_response(409)
    user = Users(username=username, password=hash_password(raw_pwd), role=role)  # 实例化修改
    db.session.add(user)
    db.session.commit()
    token = get_or_create_token(user.id)
    register_data = {'token': token, 'role': user.role}
    return Result.success(register_data, '注册成功').to_response()

# 登录接口：验证用户名和密码，复用或生成新的 token
@blue.route('/users/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    raw_pwd = decode_password(data.get('password'))
    user = Users.query.filter_by(username=username).first()  # 修改查询模型
    if not user or not check_password(raw_pwd or '', user.password):
        return Result.unauthorized('用户名或密码错误').to_response()
    token = get_or_create_token(user.id)
    login_data = {'token': token, 'role': user.role}
    return Result.success(login_data, '登录成功').to_response()

# 修改密码接口：需已登录；验证原密码后更新为新密码并失效旧 user_token
@blue.route('/users/updatepwd', methods=['PUT'])
@require_token
def change_password(current_user_id, current_user_role):
    data = request.get_json(silent=True) or {}
    old_pwd = decode_password(data.get('old_password'))
    new_pwd = decode_password(data.get('new_password'))
    if not old_pwd or not new_pwd:
        return Result.bad_request('缺少原密码或新密码参数').to_response()
    user = Users.query.get(current_user_id)  # 修改查询模型
    if not check_password(old_pwd, user.password):
        return Result.bad_request('原密码错误').to_response()
    user.password = hash_password(new_pwd)
    db.session.commit()
    from flask import current_app as app_ctx
    app_ctx.redis.delete(f'user_token:{current_user_id}')
    return Result.success(None, '密码修改成功，请重新登录').to_response()

# 登出接口：清除当前 token 与用户缓存 token，需已登录
@blue.route('/users/logout', methods=['POST'])
@require_token
def logout(current_user_id, current_user_role):
    token = request.headers.get('Authorization')
    if token and token.startswith('Bearer '):
        token = token[7:]
    from flask import current_app as app_ctx
    if token:
        app_ctx.redis.delete(f'token:{token}')
    app_ctx.redis.delete(f'user_token:{current_user_id}')
    return Result.success(None, '注销成功').to_response()




# 个人资料接口：返回当前登录用户基本信息与角色
@blue.route('/profile', methods=['GET'])
@require_token
def profile(current_user_id, current_user_role):
    user = Users.query.get(current_user_id)  # 修改查询模型
    profile_data = {'id': user.id, 'username': user.username, 'role': current_user_role}
    return Result.success(profile_data, '获取个人资料成功').to_response()

# 管理员面板接口：仅 admin 角色可访问
@blue.route('/admin/panel', methods=['GET'])
@require_role('admin')
def admin_panel(current_user_id, current_user_role):
    admin_data = {'user_id': current_user_id, 'role': current_user_role}
    return Result.success(admin_data, '管理员面板访问成功').to_response()
