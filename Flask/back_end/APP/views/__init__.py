from flask import Blueprint

# 统一的蓝图对象
blue = Blueprint('user', __name__)

# 按功能拆分的路由模块导入（导入即执行，注册到 blue 上）
from .login import *  # 登录相关
from .demo import *  # 设备 CRUD 与分页

__all__ = ['blue']
