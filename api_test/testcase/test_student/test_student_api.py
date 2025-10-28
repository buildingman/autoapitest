"""
学生API测试用例
测试学生相关的API接口
"""
import pytest
from service.student_api_service import StudentApiService
from service.user_center_api_service import UserCenter
from utils.assertions import assertion_helper


@pytest.fixture(scope="module", autouse=True)
def server(request):
    """初始化学生端API服务"""
    global student_service, env
    
    env = request.config.getoption("--env")
    
    # 初始化学生API服务
    student_service = StudentApiService(env)
    
    # 如果需要登录，可以在这里添加登录逻辑
    # user_service = UserCenter('student', env)
    # res = user_service.student_login("手机号", "密码")
    # token = res.json()['data']['token']
    # student_service.set_headers({"authorization": f"Bearer {token}"})


class TestStudentApi:
    """学生API测试类"""
    
    def setup_class(self):
        """测试类初始化"""
        pass
    
    def teardown_class(self):
        """测试类结束时需要执行的代码"""
        pass
    
    def test_get_tree_list_default(self):
        """测试获取业务树列表接口 - 默认参数"""
        response = student_service.get_tree_list()
        assert response.status_code == 200
