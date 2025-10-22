# 初始化的
from flask import Flask
from .views import blue
from .db.exts import init_exts
import redis


def create_app():
    app = Flask(__name__)

    # 注册蓝图
    app.register_blueprint(blueprint=blue)

    # 数据库配置
    HOSTNAME = "127.0.0.1"  # 数据库主机名或IP地址
    PORT = "3306"  # 数据库端口
    USENAME = "root"  # 数据库用户名
    PASSWORD = "238545"  # 数据库密码
    DATABASE = "demo"  # 数据库名称
    app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{USENAME}:{PASSWORD}@{HOSTNAME}:{PORT}/{DATABASE}?charset=utf8"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # 应用级别 SECRET_KEY（JWT 使用）
    app.config['SECRET_KEY'] = 'CHANGE_ME_TO_RANDOM_STRING'

    # Redis 配置（用于存储登录 token 等临时数据）
    app.config['REDIS_HOST'] = '127.0.0.1'          # Redis 服务器地址
    app.config['REDIS_PORT'] = 6379                 # Redis 端口，默认 6379
    app.config['REDIS_DB'] = 0                      # 使用的逻辑数据库序号，默认 0
    app.config['REDIS_DECODE_RESPONSES'] = True     # True 返回 str；False 返回 bytes
    # 创建 Redis 连接并挂载到 app，其他位置通过 current_app.redis 使用
    app.redis = redis.Redis(
        host=app.config['REDIS_HOST'],
        port=app.config['REDIS_PORT'],
        db=app.config['REDIS_DB'],
        decode_responses=app.config['REDIS_DECODE_RESPONSES']
    )

    init_exts(app=app)

    return app