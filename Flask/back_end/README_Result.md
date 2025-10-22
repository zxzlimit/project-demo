# Flask 项目统一响应格式使用说明

## 概述

本项目已引入统一的响应格式 `Result` 类，参照 Java Spring Boot 项目的设计模式，提供了一致的 API 响应结构。

## Result 类结构

```python
{
    "code": "响应码",
    "msg": "响应消息", 
    "data": "响应数据（可为null）"
}
```

## 状态码定义

- `200`: 成功
- `400`: 请求参数错误
- `401`: 未认证或 Token 失效
- `403`: 权限不足
- `404`: 资源不存在
- `500`: 服务器内部错误

## 使用方式

### 1. 导入Result类

```python
from ..common.result import Result
# 或者使用便捷函数
from ..common.result import success, error, bad_request, unauthorized, forbidden, not_found
```

### 2. 成功响应

```python
# 无数据成功响应
return Result.success().to_response()

# 带数据成功响应
return Result.success(data, "操作成功").to_response()

# 使用便捷函数
return success(data, "操作成功")
```

### 3. 错误响应

```python
# 通用错误（500）
return Result.error("系统错误").to_response()

# 请求参数错误（400）
return Result.bad_request("参数不能为空").to_response()

# 未认证错误（401）
return Result.unauthorized("Token无效").to_response()

# 权限不足错误（403）
return Result.forbidden("权限不足").to_response()

# 资源不存在错误（404）
return Result.not_found("用户不存在").to_response()

# 使用便捷函数
return bad_request("参数错误")
return unauthorized("Token无效")
```

### 4. 链式调用

```python
# 链式设置消息和数据
return Result.success().msg("自定义消息").data({"key": "value"}).to_response()
```

### 5. 自定义HTTP状态码

```python
# 指定HTTP状态码
return Result.error_with_code("409", "资源冲突").to_response(409)
```

## 实际使用示例

### 登录接口

```python
@blue.route('/users/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get('username')
    password = data.get('password')
    
    # 参数校验
    if not username or not password:
        return Result.bad_request('缺少用户名或密码').to_response()
    
    # 用户验证
    user = Users.query.filter_by(username=username).first()
    if not user or not check_password(password, user.password):
        return Result.unauthorized('用户名或密码错误').to_response()
    
    # 成功响应
    login_data = {'token': get_token(user.id), 'role': user.role}
    return Result.success(login_data, '登录成功').to_response()
```

### 获取用户信息接口

```python
@blue.route('/users/<int:user_id>', methods=['GET'])
@require_role('user')
def get_user(user_id, current_user_id, current_user_role):
    user = User.query.get(user_id)
    
    # 资源不存在
    if not user:
        return Result.not_found('用户不存在').to_response()
    
    # 成功响应
    user_data = {
        'id': user.id,
        'name': user.name,
        'role': user.role
    }
    return Result.success(user_data, '获取用户信息成功').to_response()
```

## 响应示例

### 成功响应
```json
{
    "code": "200",
    "msg": "登录成功",
    "data": {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "role": "user"
    }
}
```

### 错误响应
```json
{
    "code": "401",
    "msg": "用户名或密码错误",
    "data": null
}
```

## 便捷函数

为了简化使用，提供了模块级别的便捷函数：

```python
from ..common.result import success, error, bad_request, unauthorized, forbidden, not_found

# 直接返回Flask响应对象
return success(data, "操作成功")
return error("系统错误")
return bad_request("参数错误")
return unauthorized("Token无效")
return forbidden("权限不足") 
return not_found("资源不存在")
```

## 注意事项

1. 所有API接口都应该使用统一的Result格式返回
2. HTTP状态码会根据Result的code自动推断，也可以手动指定
3. 建议使用语义明确的便捷方法，提高代码可读性
4. 错误消息应该对用户友好，避免暴露内部实现细节