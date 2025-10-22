# 简单测试 bcrypt 哈希与校验功能
import os, sys
# 将项目根目录加入搜索路径（当前文件在 test/ 下，需要回到上一级）
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '.')))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from APP.utils.bcrypt import hash_password, check_password, decode_password


def run_tests():
    raw = 'Test123!'
    print('原始密码:', raw)
    processed = decode_password(raw)
    print('预处理后:', processed)
    hashed = hash_password(processed)
    print('哈希结果:', hashed)
    assert hashed != raw, '哈希后不应与原文相同'
    assert check_password(processed, hashed) is True, '校验应成功'
    assert check_password('WrongPass', hashed) is False, '错误密码应失败'
    print('全部断言通过')

if __name__ == '__main__':
    run_tests()
