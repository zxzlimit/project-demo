# flask db init
# flask db migrate -m "说明" && flask db upgrade
# flask db upgrade
from .users import Users
from .demo import Demo
__all__ = ['Users', 'Demo']
