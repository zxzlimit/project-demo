from ..db.exts import db

class Users(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, index=True)
    password = db.Column(db.String(128))  # 保存 bcrypt 哈希
    role = db.Column(db.String(20), server_default='user')  # 角色：user/admin
    created_at = db.Column(db.DateTime, nullable=False, server_default=db.func.now())  # 注册时间
