from ..db.exts import db

class Demo(db.Model):
    __tablename__ = 'demo'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    age = db.Column(db.Integer)
