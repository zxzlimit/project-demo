"""
通用响应格式类
参照 Java 的 Result 类设计，提供统一的 API 响应格式
"""
from typing import Any, Optional
from flask import jsonify


class Result:
    """
    统一的 API 响应格式类
    """
    
    # 常见状态码定义
    CODE_SUCCESS = "200"           # 成功
    CODE_BAD_REQUEST = "400"       # 请求参数错误
    CODE_AUTH_ERROR = "401"        # 未认证或 Token 失效
    CODE_FORBIDDEN = "403"         # 权限不足
    CODE_NOT_FOUND = "404"         # 资源不存在
    CODE_SYS_ERROR = "500"         # 服务器内部错误
    
    def __init__(self, code: str, msg: str, data: Any = None):
        """
        初始化响应对象
        
        Args:
            code: 响应码
            msg: 响应消息
            data: 响应数据
        """
        self.code = code
        self.msg = msg
        self.data = data
    
    # === 成功响应方法 ===
    
    @staticmethod
    def success(data: Any = None, msg: str = "请求成功") -> 'Result':
        """
        成功响应
        
        Args:
            data: 响应数据
            msg: 响应消息，默认为"请求成功"
            
        Returns:
            Result: 成功响应对象
        """
        return Result(Result.CODE_SUCCESS, msg, data)
    
    @staticmethod
    def success_with_msg(msg: str, data: Any = None) -> 'Result':
        """
        自定义消息的成功响应
        
        Args:
            msg: 自定义响应消息
            data: 响应数据
            
        Returns:
            Result: 成功响应对象
        """
        return Result(Result.CODE_SUCCESS, msg, data)
    
    # === 失败响应方法 ===
    
    @staticmethod
    def error(msg: str = "系统错误", data: Any = None) -> 'Result':
        """
        通用失败响应（默认系统错误）
        
        Args:
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 失败响应对象
        """
        return Result(Result.CODE_SYS_ERROR, msg, data)
    
    @staticmethod
    def error_with_code(code: str, msg: str, data: Any = None) -> 'Result':
        """
        指定错误码的失败响应
        
        Args:
            code: 错误码
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 失败响应对象
        """
        return Result(code, msg, data)
    
    # === 便捷方法（语义更明确） ===
    
    @staticmethod
    def bad_request(msg: str = "请求参数错误", data: Any = None) -> 'Result':
        """
        请求参数错误响应
        
        Args:
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 400 错误响应对象
        """
        return Result(Result.CODE_BAD_REQUEST, msg, data)
    
    @staticmethod
    def unauthorized(msg: str = "未认证或 Token 失效", data: Any = None) -> 'Result':
        """
        未认证错误响应
        
        Args:
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 401 错误响应对象
        """
        return Result(Result.CODE_AUTH_ERROR, msg, data)
    
    @staticmethod
    def forbidden(msg: str = "权限不足", data: Any = None) -> 'Result':
        """
        权限不足错误响应
        
        Args:
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 403 错误响应对象
        """
        return Result(Result.CODE_FORBIDDEN, msg, data)
    
    @staticmethod
    def not_found(msg: str = "资源不存在", data: Any = None) -> 'Result':
        """
        资源不存在错误响应
        
        Args:
            msg: 错误信息
            data: 响应数据
            
        Returns:
            Result: 404 错误响应对象
        """
        return Result(Result.CODE_NOT_FOUND, msg, data)
    
    # === 链式调用方法 ===
    
    def msg(self, msg: str) -> 'Result':
        """
        链式调用设置消息
        
        Args:
            msg: 响应消息
            
        Returns:
            Result: 当前对象
        """
        self.msg = msg
        return self
    
    def data(self, data: Any) -> 'Result':
        """
        链式调用设置数据
        
        Args:
            data: 响应数据
            
        Returns:
            Result: 当前对象
        """
        self.data = data
        return self
    
    # === 响应输出方法 ===
    
    def to_dict(self) -> dict:
        """
        转换为字典格式
        
        Returns:
            dict: 字典格式的响应数据
        """
        return {
            'code': self.code,
            'msg': self.msg,
            'data': self.data
        }
    
    def to_response(self, status_code: Optional[int] = None):
        """
        转换为 Flask 响应对象
        
        Args:
            status_code: HTTP 状态码，如果不指定则根据 code 自动推断
            
        Returns:
            Flask Response: Flask 响应对象
        """
        # 如果没有指定 HTTP 状态码，根据 code 自动推断
        if status_code is None:
            status_code = self._get_http_status_code()
        
        return jsonify(self.to_dict()), status_code
    
    def _get_http_status_code(self) -> int:
        """
        根据响应码推断 HTTP 状态码
        
        Returns:
            int: HTTP 状态码
        """
        code_map = {
            self.CODE_SUCCESS: 200,
            self.CODE_BAD_REQUEST: 400,
            self.CODE_AUTH_ERROR: 401,
            self.CODE_FORBIDDEN: 403,
            self.CODE_NOT_FOUND: 404,
            self.CODE_SYS_ERROR: 500
        }
        return code_map.get(self.code, 200)
    
    def __str__(self) -> str:
        """
        字符串表示
        
        Returns:
            str: 字符串格式
        """
        return f"Result{{code='{self.code}', msg='{self.msg}', data={self.data}}}"
    
    def __repr__(self) -> str:
        """
        对象表示
        
        Returns:
            str: 对象表示格式
        """
        return self.__str__()


# === 便捷函数（模块级别的快捷方式） ===

def success(data: Any = None, msg: str = "请求成功"):
    """成功响应的快捷函数"""
    return Result.success(data, msg).to_response()


def success_msg(msg: str, data: Any = None):
    """自定义消息成功响应的快捷函数"""
    return Result.success_with_msg(msg, data).to_response()


def error(msg: str = "系统错误", data: Any = None):
    """错误响应的快捷函数"""
    return Result.error(msg, data).to_response()


def bad_request(msg: str = "请求参数错误", data: Any = None):
    """请求参数错误的快捷函数"""
    return Result.bad_request(msg, data).to_response()


def unauthorized(msg: str = "未认证或 Token 失效", data: Any = None):
    """未认证错误的快捷函数"""
    return Result.unauthorized(msg, data).to_response()


def forbidden(msg: str = "权限不足", data: Any = None):
    """权限不足错误的快捷函数"""
    return Result.forbidden(msg, data).to_response()


def not_found(msg: str = "资源不存在", data: Any = None):
    """资源不存在错误的快捷函数"""
    return Result.not_found(msg, data).to_response()